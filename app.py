from flask import Flask, redirect, render_template, request

# In-memory storage for demo purposes.
tasks: list[dict] = []
next_id = 1

app = Flask(__name__)


def add_task(text: str) -> None:
    """Create a new task with an auto-incrementing id."""
    global next_id
    tasks.append({"id": next_id, "text": text, "done": False})
    next_id += 1


def complete_task(task_id: int) -> None:
    """Mark the task with the given id as completed."""
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            break


@app.route("/")
def index():
    # Show incomplete tasks first.
    ordered = sorted(tasks, key=lambda t: t["done"])
    return render_template("index.html", tasks=ordered)


@app.route("/add", methods=["POST"])
def add():
    task_text = request.form.get("task_text", "").strip()
    if task_text:
        add_task(task_text)
    return redirect("/")


@app.route("/complete/<int:task_id>")
def complete(task_id: int):
    complete_task(task_id)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
