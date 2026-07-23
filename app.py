import json

from flask import Flask, render_template, request, redirect

app = Flask(__name__)


def load_cats():
    try:
        with open("shelter.json", "r") as f:
            data = json.load(f)
        return data["cats"]
    except FileNotFoundError:
        return []


def save_cats(cats):
    with open("shelter.json", "w") as f:
        json.dump({"name": "Happy Paws", "cats": cats}, f, indent=2)


@app.route("/")
def home():
    cats = load_cats()
    return render_template("index.html", cats=cats, shelter_name="Happy Paws")


@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    energy = request.form.get("energy", "10")
    energy = int(energy) if energy.isdigit() else 10
    if name:
        cats = load_cats()
        new_id = max([c.get("id", 0) for c in cats], default=0) + 1
        cats.append({"id": new_id, "name": name, "energy": energy})
        save_cats(cats)
    return redirect("/")


@app.route("/update", methods=["POST"])
def update():
    cat_id = int(request.form.get("id", "0"))
    energy = request.form.get("energy", "10")
    energy = int(energy) if energy.isdigit() else 10
    cats = load_cats()
    for cat in cats:
        if cat.get("id") == cat_id:
            cat["energy"] = energy
    save_cats(cats)
    return redirect("/")


@app.route("/delete", methods=["POST"])
def delete():
    cat_id = int(request.form.get("id", "0"))
    cats = load_cats()
    cats = [c for c in cats if c.get("id") != cat_id]
    save_cats(cats)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=5001)
