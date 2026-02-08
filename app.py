#imports
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

#app config
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

#data class - row of data
class Mytask(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    complete = db.Column(db.Boolean, default=False)
    create_date = db.Column(db.DateTime, default=db.func.current_timestamp())

    def __repr__(self) -> str:
        return f"Task {self.id}"

with app.app_context():
     db.create_all()

#routes to webpages
#home page
@app.route('/', methods=['POST', 'GET']) 
def index():
    #add new task
    if request.method == 'POST' :
        current_task = request.form['content']
        new_task = Mytask(content=current_task)
        try:
            db.session.add(new_task)
            db.session.commit()
            return redirect('/')
        except Exception as e:
            print(f"Error adding task: {e}")
            return f"Error adding task: {e}"
    #show all tasks
    else:
        tasks = Mytask.query.order_by(Mytask.create_date).all()
        return render_template('index.html', tasks=tasks)
            

#delete task
@app.route("/delete/<int:id>")
def delete(id):
    delete_task = Mytask.query.get_or_404(id)
    try:
        db.session.delete(delete_task)
        db.session.commit()
        return redirect('/')
    except Exception as e:
        return f"Error deleting task: {e}"



#edit task
@app.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    task = Mytask.query.get_or_404(id)
    if request.method == 'POST':
        task.content = request.form['content']
        try:
            db.session.commit()
            return redirect('/')
        except Exception as e:
            return f"Error updating task: {e}"
    else:
        return render_template('update.html', task=task)




# runner and debugger
if __name__ == '__main__':
    app.run(debug=True)