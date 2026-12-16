from flask import Flask, render_template, request
from database import close_connection, get_submissions, init_db, insert_submission

app = Flask(__name__)


@app.teardown_appcontext
def teardown_db(exception):
    close_connection(exception)


def generate_pyramid(height):
    pyramid = []
    for i in range(1, height + 1):
        spaces = " " * (height - i)
        hashes = "#" * i
        pyramid.append(f"{spaces}{hashes}  {hashes}")
    return "<br>".join(pyramid)


def handle_build(name, height_raw):
    name = (name or "").strip()
    if not name:
        return render_template(
            "index.html",
            error="Please enter a name.",
            submissions=get_submissions(),
        ), 400
    try:
        height = int(height_raw)
    except (TypeError, ValueError):
        return render_template(
            "index.html",
            error="Invalid input. Please enter a valid number.",
            submissions=get_submissions(),
        ), 400
    if not (1 <= height <= 8):
        return render_template(
            "index.html",
            error="Height must be a number between 1 and 8.",
            submissions=get_submissions(),
        ), 400

    pyramid = generate_pyramid(height)
    insert_submission(name, height, pyramid)
    return render_template(
        "index.html",
        pyramid=pyramid,
        name=name,
        submissions=get_submissions(),
    )


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        return handle_build(request.form.get("name"), request.form.get("height"))
    if request.args.get("name") or request.args.get("height"):
        return handle_build(request.args.get("name"), request.args.get("height"))
    return render_template("index.html", submissions=get_submissions())


@app.route("/build_pyramid", methods=["GET"])
def build_pyramid():
    return handle_build(request.args.get("name"), request.args.get("height"))


with app.app_context():
    init_db()


if __name__ == "__main__":
    app.run(debug=True)
