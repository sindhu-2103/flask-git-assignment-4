from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.getenv("MONGO_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME", "assignment_db")
STUDENT_COLLECTION = os.getenv("STUDENT_COLLECTION", "students")
TODO_COLLECTION = os.getenv("TODO_COLLECTION", "todo_items")


def get_database():
    client = MongoClient(MONGO_URI)
    return client[DATABASE_NAME]


@app.route("/")
def home():
    return render_template("form.html")


@app.route("/api")
def api_data():
    with open("data/items.json", "r") as file:
        data = json.load(file)
    return jsonify(data)


@app.route("/todo")
def todo_page():
    return render_template("todo.html")


@app.route("/submit", methods=["POST"])
def submit():
    try:
        if not MONGO_URI:
            raise ValueError("MongoDB connection string is missing.")

        student_data = {
            "name": request.form.get("name"),
            "email": request.form.get("email"),
            "course": request.form.get("course")
        }

        if not student_data["name"] or not student_data["email"] or not student_data["course"]:
            raise ValueError("All fields are required.")

        database = get_database()
        database[STUDENT_COLLECTION].insert_one(student_data)
        return redirect(url_for("success"))

    except Exception as error:
        return render_template("form.html", error=str(error))


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    try:
        if not MONGO_URI:
            raise ValueError("MongoDB connection string is missing.")

        todo_item = {
            "itemId": request.form.get("itemId"),
            "itemName": request.form.get("itemName"),
            "itemDescription": request.form.get("itemDescription")
        }

        if not todo_item["itemName"] or not todo_item["itemDescription"]:
            raise ValueError("Item name and item description are required.")

        database = get_database()
        database[TODO_COLLECTION].insert_one(todo_item)
        return redirect(url_for("success"))

    except Exception as error:
        return render_template("todo.html", error=str(error))


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
