from flask_sqlalchemy import SQLAlchemy
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text
from sqlalchemy.exc import SQLAlchemyError


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", interpolate=False)
db = SQLAlchemy()

def get_database_url():
    return URL.create(
        drivername="mysql+pymysql",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=int(os.getenv("DB_PORT", "4000")),
        database=os.environ["DB_NAME"]
    )


def get_connect_args():
    ca_path = BASE_DIR / os.environ["DB_CA_PATH"]

    if not ca_path.is_file():
        raise FileNotFoundError("CA certificate not found.")

    return {
        "ssl_ca": str(ca_path),
        "ssl_verify_cert": True,
        "ssl_verify_identity": True,
        "connect_timeout": 10
    }


def test_connection():
    engine = None

    print("Connecting to TiDB...")

    try:
        engine = create_engine(
            get_database_url(),
            connect_args=get_connect_args(),
            pool_pre_ping=True
        )

        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT 1")
            ).scalar_one()

            database = connection.execute(
                text("SELECT DATABASE()")
            ).scalar_one()

            version = connection.execute(
                text("SELECT VERSION()")
            ).scalar_one()

            print("Database connection successful!")
            print(f"Connection test: {result}")
            print(f"Database name: {database}")
            print(f"Database version: {version}")

        return True

    except SQLAlchemyError as error:
        print("Database connection failed!")
        print(f"Error type: {type(error).__name__}")

        original = getattr(error, "orig", None)
        details = getattr(original, "args", ())

        if details and isinstance(details[0], int):
            print(f"Database error code: {details[0]}")

        return False

    except (KeyError, ValueError, OSError) as error:
        print("Database configuration error!")
        print(f"Error type: {type(error).__name__}")
        return False

    finally:
        if engine is not None:
            engine.dispose()


if __name__ == "__main__":
    raise SystemExit(0 if test_connection() else 1)
