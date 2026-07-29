from flask import Flask, render_template, request
from database import create_database, save_prediction
from predictor import predict_irrigation
app = Flask(__name__)

app.secret_key = "smart_irrigation_ai"

create_database()

app = Flask(__name__)

app.secret_key = "smart_irrigation_ai"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    soil_moisture = float(request.form["soil"])

    temperature = float(request.form["temperature"])

    humidity = float(request.form["humidity"])

    rainfall = float(request.form["rainfall"])

    crop = request.form["crop"]

    soil_type = request.form["soil_type"]

    result = predict_irrigation(
        soil_moisture,
        temperature,
        humidity,
        rainfall,
        crop,
        soil_type
    )

    save_prediction(
    soil_moisture,
    temperature,
    humidity,
    rainfall,
    crop,
    soil_type,
    result
)

    return render_template(
        "result.html",
        prediction=result,
        soil=soil_moisture,
        temperature=temperature,
        humidity=humidity,
        rainfall=rainfall,
        crop=crop,
        soil_type=soil_type
    )


if __name__ == "__main__":
    app.run(debug=True)