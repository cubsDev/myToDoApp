# Import necessary libraries
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Initialize the Flask app
app = Flask(__name__)
# Configure the database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)    # Initialize SQLAlchemy
migrate = Migrate(app, db)    # Initialize Migrate

# Define the Todo model
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    complete = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Todo {self.title}>'

# Define routes of main page, READ tasks
@app.route('/')
def index():
    todo_list = Todo.query.all()
    return render_template('index.html', todo_list=todo_list)

#CREATE: Add new task
@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    new_todo = Todo(title=title, complete=False)
    db.session.add(new_todo)
    db.session.commit()
    # Simplified: Calling index() directly instead of redirect
    return index()

#UPDATE: Update task status
@app.route('/update/<int:todo_id>')
def update(todo_id):
    todo = Todo.query.filter_by(id=todo_id).first()
    if todo:
        todo.complete = not todo.complete
        db.session.commit()
    # Simplified: Calling index() directly
    return index()

#DELETE: Delete task
@app.route('/delete/<int:todo_id>')
def delete(todo_id):
    todo = Todo.query.filter_by(id=todo_id).first()
    if todo:
        db.session.delete(todo)
        db.session.commit()
    # Simplified: Calling index() directly
    return index()

#UPDATE2: Edit task
@app.route('/edit/<int:todo_id>', methods=['GET', 'POST'])
def edit(todo_id):
    todo = Todo.query.filter_by(id=todo_id).first()
    
    if request.method == 'POST':
        if todo:
            todo.title = request.form['title']
            db.session.commit()
            # Simplified: Calling index() directly
            return index()
            
    return render_template('edit.html', todo=todo)

#PRIVACY: Privacy policy
@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

#COLLABORATION proposal for personalisation service provides (a part of the essay)
@app.route('/collaboration')
def collaboration():
    return render_template('collaboration.html')

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)