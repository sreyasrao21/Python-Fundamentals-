#java script object notation, used as a data tranfer language
'''
{
    "name":"Sreyas",
    "age":20,
    "id":"17217
}
'''
#json can be converted to dict in python
import json
data = {
    "name":"Sreyas",
    "age":20,
    "id":"17217"
}

with open("prac.json", "w") as file:
    json.dump(data, file)

with open("prac.json", "r") as file:
    data1 = json.load(file)
print(data1)

#dumps() -> converts json into string
json_string = json.dumps(data)
print(json_string)

#converting from string to json
data2 = json.loads(json_string)
print(data2)