import os
import joblib

from config import MODEL_PATH


def predict_irrigation(
    soil,
    temperature,
    humidity,
    rainfall,
    crop,
    soil_type
):

    if not os.path.exists(MODEL_PATH):

        return "Model not trained."

    saved = joblib.load(MODEL_PATH)

    model = saved["model"]

    crop_encoder = saved["crop_encoder"]

    soil_encoder = saved["soil_encoder"]

    try:

        crop = crop_encoder.transform([crop])[0]

        soil_type = soil_encoder.transform([soil_type])[0]

    except:

        return "Unknown Crop or Soil Type"

    prediction = model.predict([[
        soil,
        temperature,
        humidity,
        rainfall,
        crop,
        soil_type
    ]])[0]

    if prediction == 1:
        return "Irrigation Required"

    return "No Irrigation Required"