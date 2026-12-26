
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy import text

from app.core.config import (
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_USER,
    MYSQL_PASSWORD,
    MYSQL_DATABASE
)


DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=MYSQL_USER,
    password=MYSQL_PASSWORD,
    host=MYSQL_HOST,
    port=MYSQL_PORT,
    database=MYSQL_DATABASE
)


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

def test_connection():
    
    try:
        with engine.connect()as connection:
            result=connection.execute(text("Select 1"))
            print("MySql connection successful:",result.scalar())
            
    except Exception as error:
        print("MySql connection failed:", error)        