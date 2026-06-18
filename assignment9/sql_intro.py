import sqlite3


def add_publisher(cursor, name):
    try:
        cursor.execute("SELECT * FROM publishers WHERE name = ?", (name,))
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"{name} is already in the database.")
            return

        cursor.execute("INSERT INTO publishers (name) VALUES (?)", (name,))

    except sqlite3.Error as e:
        print(f"Error adding publisher {name}: {e}")


def add_magazine(cursor, name, publisher_name):
    try:
        cursor.execute("SELECT * FROM magazines WHERE name = ?", (name,))
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"{name} is already in the database.")
            return

        cursor.execute("SELECT * FROM publishers WHERE name = ?", (publisher_name,))
        results = cursor.fetchall()

        if len(results) == 0:
            print(f"There is no publisher named {publisher_name}.")
            return

        publisher_id = results[0][0]

        cursor.execute(
            "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
            (name, publisher_id)
        )

    except sqlite3.Error as e:
        print(f"Error adding magazine {name}: {e}")


def add_subscriber(cursor, name, address):
    try:
        cursor.execute(
            "SELECT * FROM subscribers WHERE name = ? AND address = ?",
            (name, address)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"{name} at {address} is already in the database.")
            return

        cursor.execute(
            "INSERT INTO subscribers (name, address) VALUES (?, ?)",
            (name, address)
        )

    except sqlite3.Error as e:
        print(f"Error adding subscriber {name}: {e}")


def add_subscription(cursor, subscriber_name, subscriber_address, magazine_name, expiration_date):
    try:
        cursor.execute(
            "SELECT * FROM subscribers WHERE name = ? AND address = ?",
            (subscriber_name, subscriber_address)
        )
        results = cursor.fetchall()

        if len(results) == 0:
            print(f"There is no subscriber named {subscriber_name} at {subscriber_address}.")
            return

        subscriber_id = results[0][0]

        cursor.execute("SELECT * FROM magazines WHERE name = ?", (magazine_name,))
        results = cursor.fetchall()

        if len(results) == 0:
            print(f"There is no magazine named {magazine_name}.")
            return

        magazine_id = results[0][0]

        cursor.execute(
            "SELECT * FROM subscriptions WHERE subscriber_id = ? AND magazine_id = ?",
            (subscriber_id, magazine_id)
        )
        results = cursor.fetchall()

        if len(results) > 0:
            print(f"{subscriber_name} already has a subscription to {magazine_name}.")
            return

        cursor.execute(
            """
            INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date)
            VALUES (?, ?, ?)
            """,
            (subscriber_id, magazine_id, expiration_date)
        )

    except sqlite3.Error as e:
        print(f"Error adding subscription: {e}")


try:
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS magazines (
        magazine_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        publisher_id INTEGER NOT NULL,
        FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscribers (
        subscriber_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscriptions (
        subscription_id INTEGER PRIMARY KEY,
        subscriber_id INTEGER NOT NULL,
        magazine_id INTEGER NOT NULL,
        expiration_date TEXT NOT NULL,
        FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
        FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id)
    )
    """)

    add_publisher(cursor, "Condé Nast")
    add_publisher(cursor, "Hearst")
    add_publisher(cursor, "Meredith")

    add_magazine(cursor, "Vogue", "Condé Nast")
    add_magazine(cursor, "Cosmopolitan", "Hearst")
    add_magazine(cursor, "People", "Meredith")

    add_subscriber(cursor, "Maya Johnson", "12 Oak Street")
    add_subscriber(cursor, "Daniel Smith", "45 Pine Avenue")
    add_subscriber(cursor, "Ava Brown", "88 Maple Drive")

    add_subscription(cursor, "Maya Johnson", "12 Oak Street", "Vogue", "2026-12-31")
    add_subscription(cursor, "Daniel Smith", "45 Pine Avenue", "Cosmopolitan", "2026-10-15")
    add_subscription(cursor, "Ava Brown", "88 Maple Drive", "People", "2027-01-20")

    conn.commit()
    
    print("\nAll Subscribers")
    cursor.execute("SELECT * FROM subscribers")
    results = cursor.fetchall()

    for row in results:
        print(row)

    print("\nMagazines Sorted by Name")
    cursor.execute("SELECT * FROM magazines ORDER BY name")
    results = cursor.fetchall()

    for row in results:
        print(row)

    print("\nMagazines Published by Condé Nast")
    cursor.execute("""
    SELECT m.name, p.name
    FROM magazines m
    JOIN publishers p
    ON m.publisher_id = p.publisher_id
    WHERE p.name = 'Condé Nast'
    """)
    results = cursor.fetchall()

    for row in results:
        print(row)

    print("Database populated successfully.")
    conn.close()

except sqlite3.Error as e:
    print(f"Database error: {e}")