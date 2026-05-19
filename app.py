import time

import pandas as pd
from sqlalchemy import create_engine, text

DATABASE_CONFIG = {
    "user": "student",
    "password": "student123",
    "host": "localhost",
    "port": 3306,
    "database": "passengers_db"
}

CONNECTION_URL = (
    "mysql+mysqlconnector://"
    f"{DATABASE_CONFIG['user']}:"
    f"{DATABASE_CONFIG['password']}@"
    f"{DATABASE_CONFIG['host']}:"
    f"{DATABASE_CONFIG['port']}/"
    f"{DATABASE_CONFIG['database']}"
)


def connect_with_retry(max_attempts=10, delay=10):
    """
    Спроби підключення до MySQL із затримкою.
    """

    for current_attempt in range(max_attempts):

        try:
            engine = create_engine(CONNECTION_URL)

            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))

            print("MySQL connection established")

            return engine

        except Exception as error:

            print(
                f"Attempt {current_attempt + 1}/{max_attempts} failed:"
                f" {error}"
            )

            time.sleep(delay)

    raise ConnectionError("Database connection failed")


def load_dataframe(engine):

    sql_query = text("SELECT * FROM passengers")

    dataframe = pd.read_sql(sql_query, engine)

    return dataframe


if __name__ == "__main__":

    db_engine = connect_with_retry()

    df = load_dataframe(db_engine)

    print(df)

    print("\nDataset shape:", df.shape)
