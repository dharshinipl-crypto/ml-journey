import json

student={
    "name":"AAA",
    "age":20,
    "bday":"sep-06"
}

with open ("student.json","w") as f:
    json.dump(student,f,indent=4)

with open ("student.json","r") as f:
    data=json.load(f)
    print(type(data))
    print(data)
print(data["name"])