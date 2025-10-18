import os
import csv
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "survey_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "participants")

client = MongoClient(MONGODB_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

output_csv = os.getenv("OUTPUT_CSV", "survey_data.csv")

# define expense category columns
categories = ["utilities", "entertainment", "school_fees", "shopping", "healthcare"]

with open(output_csv, "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = ["age", "gender", "income", "total_expense"] + categories
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for doc in collection.find():
        row = {
            "age": doc.get("age"),
            "gender": doc.get("gender"),
            "income": doc.get("income"),
            "total_expense": doc.get("total_expense", 0.0)
        }
        expenses = doc.get("expenses", {})
        for c in categories:
            row[c] = expenses.get(c, 0.0)
        writer.writerow(row)

print(f"Wrote data to {output_csv}")
