
from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        task = request.form.get("task", "").strip()

        if task:
            tasks.append({
                "name": task,
                "completed": False
            })

        return redirect("/")

    items = ""

    for i in range(len(tasks)):

        if tasks[i]["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        items += f"""
        <li>
            {tasks[i]["name"]} - {status}

            <a href="/complete/{i}">
                <button>Complete</button>
            </a>

            <a href="/delete/{i}">
                <button>Delete</button>
            </a>
        </li>
        """

    return f"""
    <html>
    <head>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Student Task Tracker - Version 2</h1>
            <p>Welcome Student! Organize Your Daily Tasks</p>

        <h2>Add New Task</h2>

        <form method="post">

            <input name="task"
                   placeholder="Enter your task"s
                   required>

            <button type="submit">Add Task</button>

        </form>

        <h2>My Tasks</h2>

        <ul>
            {items}
        </ul>

    </body>
    </html>
    """


@app.route("/complete/<int:task_id>")
def complete_task(task_id):

    if task_id < len(tasks):
        tasks[task_id]["completed"] = True

    return redirect("/")


@app.route("/delete/<int:task_id>")
def delete_task(task_id):

    if task_id < len(tasks):
        tasks.pop(task_id)

    return redirect("/")


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
