from datetime import datetime
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "todo.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date = db.Column(db.DateTime, default = datetime.utcnow)
    
    
    def __repr__(self):
        return f"{self.sno} - {self.title}"


@app.route("/", methods=['GET', 'POST'])
def hello_world():
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['description']
        todo = Todo(title=title, desc=desc)
        db.session.add(todo)
        db.session.commit()
        print(request.form['title'])

        return redirect('/')
        
    alltodo = Todo.query.all()
    return render_template("index.html", alltodo=alltodo)

@app.route("/add-todo", methods=['POST'])
def add_todo():
    title = request.form['title']
    desc = request.form['description']
    todo = Todo(title=title, desc=desc)
    db.session.add(todo)
    db.session.commit()
    return redirect("/")

@app.route("/show")
def show_todos():
    alltodo = Todo.query.all()
    print(alltodo)
    return "this is show page"
@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    contact_details = {
        "name": "Chinmay S N",
        "year": "3rd year ECE student",
        "college": "Global Academy of Technology",
        "phone": "9686517442"
    }
    return render_template("contact.html", contact=contact_details)

@app.route("/edit/<int:sno>", methods=['GET', 'POST'])
def edit(sno):
    if request.method == "POST":
        todo = Todo.query.get(sno)
        todo.title = request.form["title"]
        todo.desc = request.form["description"]
        db.session.commit()
        return redirect("/")
    todo = Todo.query.get(sno)
    return render_template("edit.html", todo=todo)

@app.route("/delete/<int:sno>")
def delete(sno):
    todo = Todo.query.get(sno)
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")

with app.app_context():
    db.create_all()
    print("Database created successfully!")

if __name__ == "__main__":
    app.run(debug=True, port = 8000)