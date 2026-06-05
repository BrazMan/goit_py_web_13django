from pymongo import MongoClient
import configparser


def get_mongodb():
    config = configparser.ConfigParser()
    config.read('utils/config.ini')

    mongo_user = config.get('DB', 'user')
    mongodb_pass = config.get('DB', 'pass')
    db_name = config.get('DB', 'db_name')
    domain = config.get('DB', 'domain')
    client = MongoClient(f"mongodb+srv://{mongo_user}:{mongodb_pass}@{domain}/{db_name}?retryWrites=true&w=majority")

    db = client.web10
    return db

