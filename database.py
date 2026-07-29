import sqlite3
from config import DATABASE_PATH


def create_database():

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS irrigation_history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        soil_moisture REAL,

        temperature REAL,

        humidity REAL,

        rainfall REAL,

        crop TEXT,

        soil_type TEXT,

        prediction TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    connection.commit()
    connection.close()


def save_prediction(
    soil,
    temperature,
    humidity,
    rainfall,
    crop,
    soil_type,
    prediction
):

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO irrigation_history
    (
        soil_moisture,
        temperature,
        humidity,
        rainfall,
        crop,
        soil_type,
        prediction
    )
    VALUES(?,?,?,?,?,?,?)
    """,
    (
        soil,
        temperature,
        humidity,
        rainfall,
        crop,
        soil_type,
        prediction
    ))

    connection.commit()
    connection.close()


def get_history():

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
    SELECT *
    FROM irrigation_history
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    connection.close()

    return data