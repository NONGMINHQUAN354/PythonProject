from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

# khóa bảo mật session
app.secret_key = "secret123"


# Trang login
@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        # tài khoản admin demo
        if username == "admin" and password == "123":

            session["user"] = username
            return redirect("/admin")

        else:
            return render_template("login.html", error="Sai tài khoản hoặc mật khẩu")

    return render_template("login.html")


# Logout
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")


# Trang chủ
@app.route("/")
def home():
    return render_template("index.html")


# Trang admin (chỉ cho login)
@app.route("/admin")
def admin():

    if "user" not in session:
        return redirect("/login")

    return render_template("admin.html")


@app.route("/program")
def program():
    return render_template("program-detail.html")


@app.route("/add-program")
def add_program():

    if "user" not in session:
        return redirect("/login")

    return render_template("add-program.html")


@app.route("/manage-course")
def manage_course():

    if "user" not in session:
        return redirect("/login")

    return render_template("manage-course.html")


if __name__ == "__main__":
    app.run(debug=True)