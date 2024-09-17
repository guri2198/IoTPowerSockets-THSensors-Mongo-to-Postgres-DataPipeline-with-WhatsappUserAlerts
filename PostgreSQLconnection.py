import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="social_media_db",
    user="your_username",
    password="your_password"
)
cur = conn.cursor()

# Create schema in PostgreSQL if not already done
create_schema_query = """
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    content TEXT
);
"""
cur.execute(create_schema_query)
conn.commit()

# Insert migrated messages
for message in messages_to_migrate:
    insert_query = "INSERT INTO messages (user_id, content) VALUES (%s, %s);"
    cur.execute(insert_query, (message["user_id"], message["content"]))
    conn.commit()

# Close connections
cur.close()
conn.close()
