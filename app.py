from flask import Flask, render_template, request, redirect
import boto3

app = Flask(__name__)

dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")
table = dynamodb.Table("college_students")

@app.route("/")
def home():
    students = table.scan().get("Items", [])
    return render_template("index.html", students=students)

@app.route("/create", methods=["POST"])
def create():
    table.put_item(Item={
        "student_id": request.form["student_id"],
        "name": request.form["name"],
        "age": int(request.form["age"]),
        "active": True,
        "subjects": ["Cloud Computing", "AWS"],
        "address": {
            "city": request.form["city"],
            "country": "India"
        }
    })
    return redirect("/")

@app.route("/update/<student_id>", methods=["POST"])
def update(student_id):
    table.update_item(
        Key={"student_id": student_id},
        UpdateExpression="SET age=:a",
        ExpressionAttributeValues={":a": int(request.form["age"])}
    )
    return redirect("/")

@app.route("/delete/<student_id>")
def delete(student_id):
    table.delete_item(Key={"student_id": student_id})
    return redirect("/")

app.run(host="0.0.0.0", port=5001)
