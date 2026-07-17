import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5532",
        database="ai",
        user="ai",
        password="ai"
    )

    print("✅ Connected to pgvector PostgreSQL successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM users")

    rows = cursor.fetchall()

    print("\nUsers Table Data:\n")

    for row in rows:
        print(row)

    cursor.close()
    connection.close()

except Exception as e:
    print("❌ Connection Failed")
    print(e)