from tinydb import TinyDB, Query
from datetime import datetime

db = TinyDB("my_mini_diary.json")

note = input("Bugün ne yaptın??: ")
db.insert({"date": str(datetime.now().date()), "note": note})

for n in db:
    print(n["date"], "-", n["note"])

