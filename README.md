# Flask To-Do Application

A simple and clean To-Do web application built using **Flask**. This app allows users to create, update, and delete tasks easily through a web interface.

## Features

* Add new tasks
* Update existing tasks
* Delete tasks
* Mark tasks as completed
* Simple and responsive interface
* Lightweight and fast

## Tech Stack

* **Backend:** Flask (Python)
* **Frontend:** HTML, CSS
* **Database:** SQLite
* **Template Engine:** Jinja2

## Project Structure

```
todo-flask/
│
├── app.py
├── templates/
│   ├── base.html
│   ├── index.html
│   └── update.html
├── static/
│   └── style.css
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```
git clone https://github.com/yourusername/todo-flask.git
cd todo-flask
```

### 2. Create a virtual environment (optional but recommended)

```
python -m venv venv
```

Activate the environment:

**Windows:**

```
venv\Scripts\activate
```

**Mac/Linux:**

```
source venv/bin/activate
```

### 3. Install dependencies

```
pip install flask
```

### 4. Run the application

```
python app.py
```

### 5. Open in browser

Go to:

```
http://127.0.0.1:5000/
```

## Usage

1. Open the application in your browser.
2. Enter a task in the input field.
3. Click **Add** to save it.
4. Use update or delete options to manage tasks.

## Future Improvements

* User authentication
* Task deadlines and reminders
* Categories and priorities
* Dark mode UI
* REST API integration

## Author

**Utkarsh Mishra**
B.Tech CSE Student
Interested in AI, Web Development, and Software Engineering.

## License

This project is open-source and available under the **MIT License**.
