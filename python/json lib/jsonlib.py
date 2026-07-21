import json

info =        """
        [
        {
            "id": 1,
            "name": "Sam",
            "role": "Admin",
            "active": true
        },
        {
            "id": 2,
            "name": "Kim",
            "role": "User",
            "active": false
        }
        ]
        """
data = json.loads(info)
print(type(data))
# print(data)

for person in data:
    print (f"{person}--->{type(person)}")
    
new_data = json.dumps(data, indent=2)
print(new_data)