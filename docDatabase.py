"""
Author: Kendall Owens
Date: 2026-06-26
Assignment: MongoDB CRUD Application (Amazon Database)
Purpose: This program demonstrates CRUD operations on a MongoDB database
         using PyMongo and a JSON dataset of Amazon reviews.
"""

import json
import pymongo
from bson.objectid import ObjectId

# *** CONNECTION & SETUP SECTION ***
# Notify when script is starting
print("Connecting to Amazon MongoDB database...")

# Connect to the Amazon MongoDB database (replace with your actual connection string)
# Example: "mongodb+srv://username:password@cluster0.mongodb.net/"
client = pymongo.MongoClient("mongodb://localhost:27017/" )

# Create/use a database
db = client["AmazonDatabase"]

# Create/use a collection in the database
collection = db["ReviewData"]


print("Importing data from JSON file into ReviewData collection...")
with open("dataset_en_dev (1).json", "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)
        collection.insert_one(data)
print("Data imported successfully!")

# Display status of database
print("List of available databases:")
print(client.list_database_names())
print("List of available collections in this database:")
print(db.list_collection_names())


# *** CRUD FUNCTION DEFINITIONS ***

def create_review():
    """*Create a new document in the ReviewData collection*"""
    print("\n--- Create New Review Document ---")
    review = {}
    review["review_id"] = input("Enter review_id: ")
    review["product_id"] = input("Enter product_id: ")
    review["reviewer_id"] = input("Enter reviewer_id: ")
    review["stars"] = input("Enter stars (0-5): ")
    review["review_body"] = input("Enter review_body: ")
    review["review_title"] = input("Enter review_title: ")
    review["language"] = input("Enter language: ")
    review["product_category"] = input("Enter product_category: ")

    result = collection.insert_one(review)
    print(f"New review inserted with _id: {result.inserted_id}")


def retrieve_one():
    """*Retrieve a single document using find_one()*"""
    print("\n--- Retrieve One Sample Document ---")
    doc = collection.find_one()
    if doc:
        print(doc)
    else:
        print("No documents found.")


def retrieve_with_filters():
    """*Retrieve documents using find() with advanced query options*"""
    while True:
        print("\n--- Advanced Query Options ---")
        print("1. Stars >= user-entered number")
        print("2. Stars < user-entered number")
        print("3. Word in review_title")
        print("4. Word in review_body")
        print("5. Return to main menu")
        choice = input("Choose an option: ")

        if choice == "1":
            # Filtering for greater than or equal to a user-entered number of stars
            stars = int(input("Enter minimum stars: "))
            query = {"stars": {"$gte": str(stars)}}
            fields = {"_id": False, "review_title": True, "stars": True}
            print(f"\nReviews with stars >= {stars}:")
            for doc in collection.find(query, fields).limit(10):
                print(doc)

        elif choice == "2":
            # Filtering for less than a user-entered number of stars
            stars = int(input("Enter maximum stars: "))
            query = {"stars": {"$lt": str(stars)}}
            fields = {"_id": False, "review_title": True, "stars": True}
            print(f"\nReviews with stars < {stars}:")
            for doc in collection.find(query, fields).limit(10):
                print(doc)

        elif choice == "3":
            # Filtering for a user-entered word within the review_title
            word = input("Enter word to search in review_title: ")
            query = {"review_title": {"$regex": word, "$options": "i"}}
            fields = {"_id": False, "review_title": True, "review_body": True}
            print(f"\nReviews with '{word}' in review_title:")
            for doc in collection.find(query, fields).limit(10):
                print(doc)

        elif choice == "4":
            # Filtering for a user-entered word within the review_body
            word = input("Enter word to search in review_body: ")
            query = {"review_body": {"$regex": word, "$options": "i"}}
            fields = {"_id": False, "review_title": True, "review_body": True}
            print(f"\nReviews with '{word}' in review_body:")
            for doc in collection.find(query, fields).limit(10):
                print(doc)

        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


def update_review_field():
    """*Allow the user to enter a field and update the value within a document*"""
    print("\n--- Update Review Document ---")
    doc_id = input("Enter the _id of the document to update: ")

    try:
        obj_id = ObjectId(doc_id)
    except Exception:
        print("Invalid _id format.")
        return

    field = input("Enter the field name to update (e.g., review_title, stars): ")
    new_value = input("Enter the new value: ")

    # Convert stars to int if updating stars
    if field == "stars":
        try:
            new_value = int(new_value)
        except ValueError:
            print("Stars must be an integer.")
            return

    update_query = {"$set": {field: new_value}}
    result = collection.update_one({"_id": obj_id}, update_query)

    if result.matched_count == 0:
        print("No document found with that _id.")
    else:
        print("Document updated successfully.")
        print("Updated document:")
        print(collection.find_one({"_id": obj_id}))


def delete_specific_document():
    """*Allow the user to enter a document ID and delete a specific document*"""
    print("\n--- Delete Specific Document ---")
    doc_id = input("Enter the _id of the document to delete: ")

    try:
        obj_id = ObjectId(doc_id)
    except Exception:
        print("Invalid _id format.")
        return

    result = collection.delete_one({"_id": obj_id})
    if result.deleted_count == 0:
        print("No document found with that _id.")
    else:
        print("Document deleted successfully.")


def remove_all_documents():
    """*Menu option to remove all documents in the collection*"""
    print("\n--- Remove All Documents ---")
    confirm = input("Are you sure you want to delete ALL documents? (yes/no): ")
    if confirm.lower() == "yes":
        result = collection.delete_many({})
        print(f"All documents removed. Count: {result.deleted_count}")
    else:
        print("Operation canceled.")


def delete_collection():
    """*Menu option to delete the collection from the Amazon database*"""
    print("\n--- Delete Collection ---")
    confirm = input("Are you sure you want to DROP the ReviewData collection? (yes/no): ")
    if confirm.lower() == "yes":
        collection.drop()
        print("ReviewData collection dropped from AmazonDatabase.")
    else:
        print("Operation canceled.")


# *** MENU LOOP SECTION ***
def main():
    """*Main menu loop allowing user to select CRUD operations*"""
    while True:
        print("\n--- MongoDB ReviewData Menu ---")
        print("1. Create new review document")
        print("2. Retrieve one sample document (find_one)")
        print("3. Advanced queries (find with filters)")
        print("4. Update a field in a document")
        print("5. Delete a specific document by _id")
        print("6. Remove all documents in collection")
        print("7. Delete the ReviewData collection")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            create_review()
        elif choice == "2":
            retrieve_one()
        elif choice == "3":
            retrieve_with_filters()
        elif choice == "4":
            update_review_field()
        elif choice == "5":
            delete_specific_document()
        elif choice == "6":
            remove_all_documents()
        elif choice == "7":
            delete_collection()
        elif choice == "8":
            print("Program has ended!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
