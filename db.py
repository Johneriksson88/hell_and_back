from tinydb import TinyDB, Query

db = TinyDB('db.json')

db.insert({'name': 'Alice', 'score': 10})
print(db.all())