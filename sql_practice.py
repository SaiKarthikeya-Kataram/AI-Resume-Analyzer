
import sqlite3

# Connect to a temporary in-memory database
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

# Enable foreign key enforcement in SQLite
cursor.execute("PRAGMA foreign_keys = ON")

# CREATE TABLE
cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")

cursor.execute("""
CREATE TABLE analyses (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    target_role TEXT NOT NULL,
    score INTEGER CHECK (score BETWEEN 0 AND 100),
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

# INSERT USERS
users = [
    (1, "Karthikeya", "sai@example.com"),
    (2, "Rahul", "rahul@example.com"),
    (3, "Priya", "priya@example.com"),
    (4, "Arjun", "arjun@example.com")
]

cursor.executemany(
    "INSERT INTO users VALUES (?, ?, ?)",
    users
)

# INSERT ANALYSES
analyses = [
    (101, 1, "AI Engineer", 85),
    (102, 2, "Developer", 72),
    (103, 1, "ML Engineer", 90),
    (104, 3, "Data Scientist", 78),
    (105, 2, "AI Engineer", 65)
]

cursor.executemany(
    "INSERT INTO analyses VALUES (?, ?, ?, ?)",
    analyses
)

connection.commit()


# Helper function to display query results
def display(title, query, parameters=()):
    print(f"\n--- {title} ---")

    cursor.execute(query, parameters)

    for row in cursor.fetchall():
        print(row)


# READ
display(
    "All Users",
    "SELECT * FROM users"
)

# WHERE
display(
    "Scores Above or Equal to 80",
    "SELECT * FROM analyses WHERE score >= ?",
    (80,)
)

# ORDER BY and LIMIT
display(
    "Top 2 Analyses",
    "SELECT * FROM analyses ORDER BY score DESC LIMIT 2"
)

# AGGREGATE FUNCTIONS
display(
    "Analysis Statistics",
    """
    SELECT COUNT(*), SUM(score), AVG(score),
           MAX(score), MIN(score)
    FROM analyses
    """
)

# GROUP BY and HAVING
display(
    "Users With At Least 2 Analyses",
    """
    SELECT user_id, COUNT(*)
    FROM analyses
    GROUP BY user_id
    HAVING COUNT(*) >= 2
    """
)

# INNER JOIN
display(
    "Inner Join",
    """
    SELECT users.name, analyses.target_role, analyses.score
    FROM users
    INNER JOIN analyses
    ON users.id = analyses.user_id
    """
)

# LEFT JOIN
display(
    "Left Join",
    """
    SELECT users.name, analyses.target_role, analyses.score
    FROM users
    LEFT JOIN analyses
    ON users.id = analyses.user_id
    """
)

# UPDATE
cursor.execute(
    "UPDATE users SET name = ? WHERE id = ?",
    ("Sai Karthikeya", 1)
)

display(
    "Updated User",
    "SELECT * FROM users WHERE id = 1"
)

# DELETE
cursor.execute(
    "DELETE FROM analyses WHERE id = ?",
    (105,)
)

display(
    "Remaining Analyses",
    "SELECT * FROM analyses"
)

connection.commit()
connection.close()

print("\nSQL practice completed successfully!")
