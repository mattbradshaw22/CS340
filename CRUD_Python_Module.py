# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 
from pprint import pprint  # import pretty print 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, USER, PASS): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = 'aacuser' 
        PASS = 'password1' 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        uri = "mongodb://%s:%s@%s:%d/?authSource=%s" % (USER, PASS, HOST, PORT, DB)
        self.client = MongoClient(uri) 
        self.database = self.client[DB] 
        self.collection = self.database[COL] 

    # Create a method to return the next available record number for use in the create method
            
    # define the create method to implement the C in CRUD. 
    def create(self, data): 
        #if the data in not none
        if data is not None: 
            # variable results is set to the insert one function of the data in the 
            # animals collection of the aac database of the mongodb defined by self
            result = self.database.animals.insert_one(data)  # data should be dictionary 
           
            # return bool true or false of inserted object if inserted
            return result.inserted_id
            
    
        
        # else raise an exception if no data was provided
        else: 
            raise Exception("Nothing to save, because data parameter is empty") 

    # define the read method to implement the R in CRUD.
    def read(self, query: dict, projection: dict | None = None):
    
        cursor = self.collection.find(query, projection or {})
        return list(cursor)

        
    # define the update method to implement the U in Crud
    def update(self, query, updated_values):
        
        # if the data is not none
        if query is not None:
            
            # set the variable result to the update one function of the provided 
            # parameters in the animals collection of the aac database of the mongodb 
            # specified by self
            
           
            result = self.database.animals.update_many(query, {"$set": updated_values })
            
            # return the matched count and modified count of the result from the database
            return {
                "matched count": result.matched_count,
                "modified count": result.modified_count
                }
        
        # else raise an exception that the query was empty    
        else:
            raise Exception("Nothing to update because query is empty.")
             
            
    # define the delete method to implement D in CRUD
    def delete(self, query):
        
        # if the query is not none
        if query is not None:
            
            # variable result set to the delete one function of the provided query from 
            # the animals collection of the aac database of mongodb specified by self
            result = self.database.animals.delete_one(query)
            
            # return the deleted count of result
            return { "deleted count": result.deleted_count}
        
        # else raise an exception that there is nothing to delete if the query is empty
        else:
            raise Exception("Nothing to delete because query is empty")
        
    
                
                
         