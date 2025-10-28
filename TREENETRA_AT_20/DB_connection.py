import oracledb

# Thin mode (does not require Oracle Client)
connection = oracledb.connect(
    user="system",
    password="Password@108**",
    dsn="localhost:1521/SYS$USERS"  # e.g., "localhost:1521/orclpdb1"
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM employees")

for row in cursor:
    print(row)

cursor.close()
connection.close()
