"""Offline exercise: report on a normalized, fictional vulnerability register."""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

SLA_DAYS = {'Critical': 1, 'High': 7, 'Medium': 30, 'Low': 90}


def report(sample):
    today = date.fromisoformat(sample['as_of'])
    assets = sample['assets']
    if not assets or not all(type(flag) is bool for flag in assets.values()):
        raise ValueError('expected an inventory with boolean coverage flags')
    assessed = {name for name, flag in assets.items() if flag}
    seen, open_assets = set(), set()
    closed = overdue = 0
    for t in sample['tickets']:
        ident, asset = t['id'], t['asset']
        detected = date.fromisoformat(t['detected'])
        if ident in seen or asset not in assessed or detected > today:
            raise ValueError(f'{ident}: duplicate ticket, unassessed/unknown asset, or future detection')
        seen.add(ident)
        due = detected + timedelta(days=SLA_DAYS[t['severity']])
        fixed = date.fromisoformat(t['fixed']) if t['fixed'] else None
        r = t['recheck']
        if (r and fixed and r['result'] == 'clear' and r['evidence'].strip()
                and (r['asset'], r['issue']) == (asset, t['issue'])
                and detected <= fixed <= date.fromisoformat(r['date']) <= today):
            status = 'CLOSED' if date.fromisoformat(r['date']) <= due else 'CLOSED_LATE'
            closed += 1
        else:
            status = 'OPEN_OVERDUE' if today > due else 'OPEN'
            overdue += status == 'OPEN_OVERDUE'
            open_assets.add(asset)
        print(f'{ident} {status} due={due} owner={t["owner"]}')
    print(f'coverage={len(assessed)}/{len(assets)}; checked_without_open_vulnerabilities={len(assessed - open_assets)}; unassessed={len(assets) - len(assessed)}')
    print(f'closed={closed}; open={len(seen) - closed}; open_overdue={overdue}')


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('79-sample.json')
    report(json.loads(path.read_text(encoding='utf-8')))
