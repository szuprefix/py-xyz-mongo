import pymongo
from .config import SERVER, DB

def loadMongoDB(server=SERVER, db=DB, timeout=TIMEOUT):
    client = pymongo.MongoClient(server, serverSelectionTimeoutMS=timeout)
    return getattr(client, db)

