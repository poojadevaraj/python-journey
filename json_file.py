import json
# Python dictionary
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "hobbies": ["reading", "coding", "gaming"]
}
# Writing JSON
with open("person.json", "w") as file:
    json.dump(person, file, indent=4)
# Reading JSON
with open("person.json", "r") as file:
    data = json.load(file)
print(data["name"]) # Alice
print(data["hobbies"]) # ["reading", "coding", "gaming"]