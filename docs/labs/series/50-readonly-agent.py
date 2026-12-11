from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing, clock
from ai_local import infer
name=begin(); db=client('dynamodb')
menu='root ::= "stock" | "hours" | [0-9]+'
with ExitStack() as done:
    call(db.create_table,TableName=name,KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}],AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}],BillingMode='PAY_PER_REQUEST')
    done.callback(call,db.delete_table,TableName=name)
    for tool,value in [('stock','73'),('hours','19')]:
        call(db.put_item,TableName=name,Item={'pk':{'S':tool},'value':{'N':value}})
    def run(question,max_steps):
        history=[]; steps=[]
        for _ in range(max_steps):
            observation=history[-1] if history else None
            prompt=('You are answering a store question. When there is no tool result, output only the tool name: stock (inventory) or hours (closing time). When you have a result, answer with only the number.\n'
                    'Question: How many bags remain? Tool result: none. Output: stock\n'
                    'Question: When do you close? Tool result: none. Output: hours\n'
                    'Question: How many bags remain? Tool result: There are 5 bags. Output: 5\n'
                    'Question: When do you close? Tool result: The shop closes at 18. Output: 18\n'
                    'Question: '+question+' Tool result: '+(observation or 'none')+'. Output:')
            if observation: prompt='Store agent: '+question+'\nRead-only tool observation: '+observation+'\nIf sufficient, answer with only the number from the tool; otherwise request another tool. Answer:'
            choice=infer(prompt,menu,8)
            if choice.isdecimal():
                steps.append('answer');return steps,choice if history else None
            steps.append(choice)
            check(choice in {'stock','hours'},'unapproved tool')
            row=call(db.get_item,TableName=name,Key={'pk':{'S':choice}},ConsistentRead=True)['Item']
            v=row['value']['N']; history.append(f'There are {v} items in stock.' if choice=='stock' else f'The shop closes at {v}.'); print('observed: tool returned',history[-1])
        return steps,None
    q1='How many items are in stock?'; q2='At what hour does the store close?'
    for q,t,val in [(q1,'stock','73'),(q2,'hours','19')]:
        steps,answer=run(q,3);check(steps==[t,'answer'] and answer==val,'wrong route, termination or answer: '+str((steps,answer)))
        print('observed: route',steps,'final',answer)
    steps,answer=run(q1,1);check(steps==['stock'] and answer is None,'step bound failed')
    print('RESULT: stock -> numeric answer 73; hours -> numeric answer 19')
    print('PASS: budget=1 returned no final answer after one inventory lookup')
missing(db.describe_table,{'ResourceNotFoundException'},TableName=name)
print('CLEAN: store tool data table absent')
