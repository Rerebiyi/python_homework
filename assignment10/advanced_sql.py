import sqlite3

conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

# Task 1: Complex JOINs with Aggregation
query = """
SELECT orders.order_id,
       SUM(products.price * line_items.quantity) AS total_price
FROM orders
JOIN line_items
    ON orders.order_id = line_items.order_id
JOIN products
    ON line_items.product_id = products.product_id
GROUP BY orders.order_id
ORDER BY orders.order_id
LIMIT 5;
"""

cursor.execute(query)
results = cursor.fetchall()

for row in results:
    print(f"Order ID: {row[0]}, Total Price: {row[1]}")


# Task 2: Understanding Subqueries
query = """
SELECT c.customer_name,
       AVG(order_totals.total_price) AS average_total_price
FROM customers AS c
LEFT JOIN (
    SELECT orders.customer_id AS customer_id_b,
           orders.order_id,
           SUM(products.price * line_items.quantity) AS total_price
    FROM orders
    JOIN line_items
        ON orders.order_id = line_items.order_id
    JOIN products
        ON line_items.product_id = products.product_id
    GROUP BY orders.order_id
) AS order_totals
    ON c.customer_id = order_totals.customer_id_b
GROUP BY c.customer_id
ORDER BY c.customer_id;
"""

cursor.execute(query)
results = cursor.fetchall()

for row in results:
    print(f"Customer: {row[0]}, Average Total Price: {row[1]}")


# Task 3: An Insert Transaction Based on Data
order_id = None

try:
    cursor.execute("BEGIN")

    cursor.execute("""
    SELECT customer_id
    FROM customers
    WHERE customer_name = 'Perez and Sons';
    """)
    customer_id = cursor.fetchone()[0]

    cursor.execute("""
    SELECT employee_id
    FROM employees
    WHERE first_name = 'Miranda'
      AND last_name = 'Harris';
    """)
    employee_id = cursor.fetchone()[0]

    cursor.execute("""
    SELECT product_id
    FROM products
    ORDER BY price
    LIMIT 5;
    """)
    products = cursor.fetchall()

    cursor.execute("""
    INSERT INTO orders (customer_id, employee_id, date)
    VALUES (?, ?, date('now'))
    RETURNING order_id;
    """, (customer_id, employee_id))

    order_id = cursor.fetchone()[0]

    for product in products:
        cursor.execute("""
        INSERT INTO line_items (order_id, product_id, quantity)
        VALUES (?, ?, ?);
        """, (order_id, product[0], 10))

    conn.commit()

except Exception as e:
    conn.rollback()
    print("Error:", e)

if order_id is not None:
    query = """
    SELECT li.line_item_id,
           li.quantity,
           p.product_name
    FROM line_items AS li
    JOIN products AS p
        ON li.product_id = p.product_id
    WHERE li.order_id = ?;
    """

    cursor.execute(query, (order_id,))
    results = cursor.fetchall()

    for row in results:
        print(f"Line Item ID: {row[0]}, Quantity: {row[1]}, Product: {row[2]}")

# Task 4: Aggregation with HAVING
query = """
SELECT e.employee_id,
       e.first_name,
       e.last_name,
       COUNT(o.order_id) AS order_count
FROM employees AS e
JOIN orders AS o
    ON e.employee_id = o.employee_id
GROUP BY e.employee_id
HAVING COUNT(o.order_id) > 5
ORDER BY e.employee_id;
"""

cursor.execute(query)
results = cursor.fetchall()

for row in results:
    print(f"Employee ID: {row[0]}, Name: {row[1]} {row[2]}, Order Count: {row[3]}")

conn.close()