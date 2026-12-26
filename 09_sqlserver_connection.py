import pyodbc
connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=CampusCyberGuardLab;"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

connection = pyodbc.connect(connection_string)
cursor = connection.cursor()
cursor.execute("select db_name()")
result = cursor.fetchone()
print(f"Connected to database: {result[0]}")
cursor.close()
connection.close()