
from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash
)
from flask_login import (
    login_user, logout_user, login_required, current_user
)

from app import db
from app.models import User, TodoList, Task

main = Blueprint("main", __name__)


# ---------------- AUTHENTICATION ----------------

@main.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return redirect(url_for("main.login"))


@main.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        if not email or not password or not confirm:
            flash("All fields are required.", "danger")
        elif len(password) < 8:
            flash("Password must contain at least 8 characters.", "danger")
        elif password != confirm:
            flash("Passwords do not match.", "danger")
        else:
            user = User(email=email)
            user.set_password(password)

            try:
                db.session.add(user)
                db.session.commit()
                flash("Account created successfully. Please log in.", "success")
                return redirect(url_for("main.login"))
            except Exception:
                db.session.rollback()
                flash("Unable to create account. Check the email and try again.", "danger")

    return render_template("register.html")


@main.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("main.dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html")


@main.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have logged out successfully.", "success")
    return redirect(url_for("main.login"))


# ---------------- DASHBOARD ----------------

@main.route("/dashboard")
@login_required
def dashboard():
    lists = TodoList.query.filter_by(
        user_id=current_user.id
    ).order_by(TodoList.id.desc()).all()

    return render_template("dashboard.html", lists=lists)


# ---------------- LIST MANAGEMENT ----------------

@main.route("/lists/create", methods=["POST"])
@login_required
def create_list():
    name = request.form.get("name", "").strip()

    if not name:
        flash("List name cannot be empty.", "danger")
    elif len(name) > 100:
        flash("List name cannot exceed 100 characters.", "danger")
    else:
        new_list = TodoList(
            name=name,
            user_id=current_user.id
        )
        db.session.add(new_list)
        db.session.commit()
        flash("List created successfully.", "success")

    return redirect(url_for("main.dashboard"))


@main.route("/lists/<int:list_id>")
@login_required
def view_list(list_id):
    todo_list = TodoList.query.filter_by(
        id=list_id,
        user_id=current_user.id
    ).first_or_404()

    tasks = Task.query.filter_by(
        list_id=todo_list.id
    ).order_by(Task.is_done.asc(), Task.id.desc()).all()

    return render_template(
        "list_detail.html",
        todo_list=todo_list,
        tasks=tasks
    )


@main.route("/lists/<int:list_id>/rename", methods=["POST"])
@login_required
def rename_list(list_id):
    todo_list = TodoList.query.filter_by(
        id=list_id,
        user_id=current_user.id
    ).first_or_404()

    name = request.form.get("name", "").strip()

    if not name:
        flash("List name cannot be empty.", "danger")
    elif len(name) > 100:
        flash("List name cannot exceed 100 characters.", "danger")
    else:
        todo_list.name = name
        db.session.commit()
        flash("List renamed successfully.", "success")

    return redirect(url_for("main.view_list", list_id=list_id))


@main.route("/lists/<int:list_id>/delete", methods=["POST"])
@login_required
def delete_list(list_id):
    todo_list = TodoList.query.filter_by(
        id=list_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(todo_list)
    db.session.commit()

    flash("List and its tasks deleted successfully.", "success")
    return redirect(url_for("main.dashboard"))


# ---------------- TASK MANAGEMENT ----------------

def get_owned_task(task_id):
    return Task.query.join(TodoList).filter(
        Task.id == task_id,
        TodoList.user_id == current_user.id
    ).first_or_404()


@main.route("/lists/<int:list_id>/tasks/create", methods=["POST"])
@login_required
def create_task(list_id):
    todo_list = TodoList.query.filter_by(
        id=list_id,
        user_id=current_user.id
    ).first_or_404()

    text = request.form.get("text", "").strip()

    if not text:
        flash("Task cannot be empty.", "danger")
    elif len(text) > 255:
        flash("Task cannot exceed 255 characters.", "danger")
    else:
        task = Task(text=text, list_id=todo_list.id)
        db.session.add(task)
        db.session.commit()
        flash("Task added successfully.", "success")

    return redirect(url_for("main.view_list", list_id=list_id))


@main.route("/tasks/<int:task_id>/edit", methods=["POST"])
@login_required
def edit_task(task_id):
    task = get_owned_task(task_id)
    text = request.form.get("text", "").strip()

    if not text:
        flash("Task cannot be empty.", "danger")
    elif len(text) > 255:
        flash("Task cannot exceed 255 characters.", "danger")
    else:
        task.text = text
        db.session.commit()
        flash("Task updated successfully.", "success")

    return redirect(url_for("main.view_list", list_id=task.list_id))


@main.route("/tasks/<int:task_id>/toggle", methods=["POST"])
@login_required
def toggle_task(task_id):
    task = get_owned_task(task_id)
    task.is_done = not task.is_done
    db.session.commit()

    return redirect(url_for("main.view_list", list_id=task.list_id))


@main.route("/tasks/<int:task_id>/delete", methods=["POST"])
@login_required
def delete_task(task_id):
    task = get_owned_task(task_id)
    list_id = task.list_id

    db.session.delete(task)
    db.session.commit()

    flash("Task deleted successfully.", "success")
    return redirect(url_for("main.view_list", list_id=list_id))
