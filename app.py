
# app.py - Flask app for house price prediction
from flask import Flask, request, jsonify, render_template_string
import joblib
import pandas as pd

app = Flask(__name__)

# load the saved model (it already has all cleaning steps inside)
model = joblib.load("house_model.pkl")

page = (
    "<h2>House Price Predictor</h2>"
    "<form method='post' action='/'>"
    "Area (sqft): <input name='area_sqft' value='1200'><br><br>"
    "Bedrooms: <input name='bedrooms' value='3'><br><br>"
    "Bathrooms: <input name='bathrooms' value='2'><br><br>"
    "House age (years): <input name='house_age' value='5'><br><br>"
    "Location: <select name='location'>"
    "<option value='city_centre'>city_centre</option>"
    "<option value='suburb'>suburb</option>"
    "<option value='village'>village</option>"
    "</select><br><br>"
    "<button type='submit'>Predict</button>"
    "</form>"
    "{% if price %}<h3>Predicted price: Rs. {{ price }}</h3>{% endif %}"
)

def make_prediction(info):
    row = pd.DataFrame([{
        "area_sqft": float(info["area_sqft"]),
        "bedrooms": float(info["bedrooms"]),
        "bathrooms": float(info["bathrooms"]),
        "house_age": float(info["house_age"]),
        "location": info["location"],
    }])
    return float(model.predict(row)[0])

@app.route("/", methods=["GET", "POST"])
def home():
    price = None
    if request.method == "POST":
        price = format(round(make_prediction(request.form)), ",")
    return render_template_string(page, price=price)

@app.route("/predict", methods=["POST"])
def predict():
    info = request.get_json()
    price = make_prediction(info)
    return jsonify({"predicted_price": round(price)})

if __name__ == "__main__":
    app.run(debug=True)
