from flask import Flask, render_template, request, redirect, send_file
import csv
import os

app = Flask(__name__)

# Create feedback.csv with headers if not exists
if not os.path.exists("feedback.csv"):
    with open("feedback.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Email", "Rating", "Comments"])

@app.route("/")
def form():
    return render_template("feedback.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]
    rating = request.form["rating"]
    comments = request.form["comments"]

    with open("feedback.csv", mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, email, rating, comments])

    return redirect("/thanks")

@app.route("/thanks")
def thanks():
    return render_template("thanks.html")

# Simple admin page: add ?pwd=admin123 to access
@app.route("/admin")
def admin():
    pwd = request.args.get("pwd", "")
    if pwd != "admin123":  # change password as you like
        return "<h3>Unauthorized. Add '?pwd=admin123' at URL to view admin page.</h3>"
    feedback_entries = []
    with open("feedback.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            feedback_entries.append(row)
    return render_template("admin.html", feedback=feedback_entries)

@app.route("/export")
def export():
    pwd = request.args.get("pwd", "")
    if pwd != "admin123":
        return "<h3>Unauthorized.</h3>"
    return send_file("feedback.csv", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
