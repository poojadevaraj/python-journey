#key value pair
#A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
customer = {
    "name":"abc efg",
    "age":25,
    "is_varified":True,
}
print(customer["name"])
customer["phone"] = 31313313
print(customer)
print(customer.get("birthdate", "Jan 1st 1988")) #if birthdate key has its value then return value otherwise return this value