from pymongo import MongoClient
from db_config import MONGO_URI, MONGO_DB

client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
col = db["students"]

def menu():
    while True:
        print("\n--- MongoDB MENU ---")
        print("1 Insert")
        print("2 View")
        print("3 Update")
        print("4 Delete")
        print("5 Filter")
        print("6 Exit")

        ch = input("Choice: ")

        if ch == "1":
            doc = {
                "name": input("Name: "),
                "age": int(input("Age: ")),
                "course": input("Course: ")
            }
            col.insert_one(doc)
            print("Inserted")

        elif ch == "2":
            for d in col.find():
                print(d)

        elif ch == "3":
            name = input("Name to update: ")
            col.update_one(
                {"name": name},
                {"$set": {"course": input("New course: ")}}
            )

        elif ch == "4":
            name = input("Name to delete: ")
            col.delete_one({"name": name})

        elif ch == "5":
            c = input("Course filter: ")
            for d in col.find({"course": c}):
                print(d)

        elif ch == "6":
            break

menu()
