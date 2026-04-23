# Example Python Code to Insert a Document

from pymongo import MongoClient
from bson.objectid import ObjectId  # not needed for this assignment


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Connection Variables
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        
        # Initialize Connection using passed-in credentials
        self.client = MongoClient('mongodb://%s:%s@%s:%d/?authSource=aac' % (username, password, HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Create method
    def create(self, data):
        try:
            if data is not None:
                self.collection.insert_one(data)
                return True
            else:
                return False
        except Exception as e:
            print("Error during insert:", e)
            return False

    # Read method
    def read(self, query):
        try:
            if query is not None:
                results = self.collection.find(query)
                return list(results)
            else:
                return []
        except Exception as e:
            print("Error during read:", e)
            return []

    # Update method
    def update(self, query, new_values):
        try:
            if query is not None and new_values is not None:
                result = self.collection.update_many(query, {"$set": new_values})
                return result.modified_count
            else:
                return 0
        except Exception as e:
            print("Error during update:", e)
            return 0

    # Delete method
    def delete(self, query):
        try:
            if query is not None:
                result = self.collection.delete_many(query)
                return result.deleted_count
            else:
                return 0
        except Exception as e:
            print("Error during delete:", e)
            return 0