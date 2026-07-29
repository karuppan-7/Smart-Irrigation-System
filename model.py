import os
import joblib
import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

from config import DATASET_PATH, MODEL_PATH


def train_model():

    if not os.path.exists(DATASET_PATH):
        print("Dataset not found!")
        return

    data = pd.read_csv(DATASET_PATH)

    crop_encoder = LabelEncoder()
    soil_encoder = LabelEncoder()

    data["Crop"] = crop_encoder.fit_transform(data["Crop"])
    data["SoilType"] = soil_encoder.fit_transform(data["SoilType"])

    X = data.drop("Irrigation", axis=1)
    y = data["Irrigation"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = DecisionTreeClassifier(random_state=42)

    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    accuracy = accuracy_score(y_test, prediction)

    print(f"Model Accuracy : {accuracy*100:.2f}%")

    joblib.dump(
        {
            "model": model,
            "crop_encoder": crop_encoder,
            "soil_encoder": soil_encoder
        },
        MODEL_PATH
    )

    print("Model Saved Successfully")


if __name__ == "__main__":
    train_model()