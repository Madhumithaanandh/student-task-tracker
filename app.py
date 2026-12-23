from flask import Flask, request, redirect, render_template

app = Flask(__name__)

tasks = []


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        task_name = request.form.get("task")

        if task_name and task_name.strip():
            tasks.append({
                "name": task_name.strip(),
                "completed": False
            })

        return redirect("/")

    return render_template("index.html", tasks=tasks)


@app.route("/complete/<int:task_id>")
def complete_task(task_id):

    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = True

    return redirect("/")


@app.route("/delete/<int:task_id>")
def delete_task(task_id):

    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)