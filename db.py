from tinydb import TinyDB, Query

db = TinyDB("db.json")

print(db.all())
