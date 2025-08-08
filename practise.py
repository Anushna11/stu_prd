import pymongo
client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["first_project"]
collection=db["first"]
n=int(input("Enter number of students:"))
for i in range(n):
    n = input("Enter name: ")
    age = input("Enter age: ")
    roll = input("Enter roll: ")
    phn = input("Enter phn: ")
    add = input("Enter address: ")
    collection.insert_one({
        "name": n, 
        "age": age,
        "roll": roll,
        "phn": phn,
        "address": add
    })