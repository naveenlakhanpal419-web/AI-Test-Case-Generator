from app.database.connection import test_connection  as check_database_connection

def test_mysql_connection():
    check_database_connection()