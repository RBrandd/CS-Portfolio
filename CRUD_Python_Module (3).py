# CRUD Pythin Module
# CS 340 Module Four Milestone

from pymongo import MongoClient
from pymongo.errors import PyMongoError

class AnimalShelter:
    """CRUD operations for the Animal collection in MongoDB."""
    
    def __init__(self, user, password):
        # MongoDB connection variables
        
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        
        # Initialize MongoDB connection
        try:
            self.client = MongoClient(
                host=HOST,
                port=PORT,
                username=user,
                password=password,
                authSource='admin'
            )
        
            self.database = self.client[DB]
            self.collection = self.database[COL]
            self.client.admin.command('ping')
            
            print("MongoDB connection initialized.")
                  
        except PyMongoError as e:
                  print("MongoDB connection error:", e)
        
    def create(self, data):
        """Insert a document and return True if successful."""
        
        if not isinstance(data, dict) or not data:
            return False
        
        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        
        except PyMongoError as e:
            print("Error inserting document:", e)
            return False
        
    def read(self, query):
        """Find matching documents and return them as a list."""
        
        if not isinstance(query, dict):
            return []
        
        try:
            cursor = self.collection.find(query)
            results = list(cursor)
            return results
        
        except PyMongoError as e:
            print("Error reading documents:", e)
            return []
    
    def update(self, query, update_data):
        """Update matching documents and return the number modified."""
        
        if not isinstance(query, dict):
            return 0
        
        if not isinstance(update_data, dict) or not update_data:
            return 0
        
        try:
            result = self.collection.update_many(
                query,
                update_data
            )
            
            return result.modified_count
        
        except PyMongoError as e:
            print("Error updating documents:", e)
            return 0
    
    def delete(self, query):
        """Delete matching documents and return the number deleted."""
        
        if not isinstance(query, dict):
            return 0
        
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        
        except PyMongoError as e:
            print("Error deleting documents:", e)
            return 0