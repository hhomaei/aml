import pickle

import pandas as pd
from flask import Flask, request, render_template, jsonify

app = Flask(__name__)

model = pickle.load(open("../knn-model.pkl", "rb"))

FEATURES = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
SPECIES = ["Setosa", "Versicolor", "Virginica"]


def make_prediction(source):
    # Read each measurement by name, in the order the model was trained on
    values = [float(source[name]) for name in FEATURES]
    features = pd.DataFrame([values], columns=FEATURES)

    output = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]

    return SPECIES[output], dict(zip(SPECIES, probabilities))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    species, probabilities = make_prediction(request.form)

    return render_template(
        "index.html",
        prediction_text="Likely species: Iris {}".format(species),
        probabilities=probabilities,
    )


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json(silent=True)

    try:
        species, probabilities = make_prediction(data)
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Send JSON with numeric values for: " + ", ".join(FEATURES)), 400

    return jsonify(
        species=species,
        probabilities={name: round(float(p), 2) for name, p in probabilities.items()},
    )


if __name__ == "__main__":
    app.run(debug=True)
