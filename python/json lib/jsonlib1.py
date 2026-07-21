import json
with open ("states.json") as f:
    data = json.load(f)
for i in data:
    print(i['state'])
for i in data:
    del(i['official_language'])

with open('udt_states.json','w') as f:
    json.dump(data,f,indent=2)
    