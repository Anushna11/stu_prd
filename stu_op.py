import pymongo
client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["first_project"]
collection=db["first"]
print(list(collection.find()))
#q=input("whether you want to update (yes/no) :")
#if q=="yes":
 #   u=input("which do you want to update:")
  # w=input("update value:")
   # collection.update_one({"name":v},{"$set":{u:w}})
#r=input("Whether you want to delete (yes/no):")
#if r=="yes":
     
#   y=input("which person name:")
#    collection.delete_one({"name": y})

s = input("\nDo you want to search ? (yes/no): ")
if s.lower() == "yes":
    phone = input("Enter the  search: ")
    result = collection.find_one({"phn": phone})
 