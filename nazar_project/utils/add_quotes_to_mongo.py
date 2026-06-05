import json
from bson.objectid import ObjectId

from pymongo import MongoClient
import configparser


config = configparser.ConfigParser()
config.read('config.ini')

mongo_user = config.get('DB', 'user')
mongodb_pass = config.get('DB', 'pass')
db_name = config.get('DB', 'db_name')
domain = config.get('DB', 'domain')
client = MongoClient(f"mongodb+srv://{mongo_user}:{mongodb_pass}@{domain}/{db_name}?retryWrites=true&w=majority")

db = client.web10

with open('quotes.json', 'r', encoding='utf-8') as json_file:
    quotes = json.load(json_file)

for quote in quotes:
    author = db.authors.find_one({'fullname': quote['author']})
    if author:
        db.quotes.insert_one({'quote': quote['quote'],
                              'tags': quote['tags'],
                              'author': ObjectId(author['_id'])})
