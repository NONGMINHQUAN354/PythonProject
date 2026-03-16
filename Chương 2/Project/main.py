from flask import Flask, template_rendered, request, render_template

app = Flask(__name__)
app.template_folder = "templates"
app.static_folder = "static"
@app.route("/")
def user():
    return render_template ("index.html")

@app.route("/loadAccount")
def loadAcount():
    acc = "Fleix"
    return render_template("account.html", account = acc);
@app.route("/noAccount")
def noAccount():
    acc = ""
    return render_template("account.html", account=acc);
if __name__ == '__main__':
    app.run()