import sqlite3
import pandas as pd

try:
    with sqlite3.connect("../db/lesson.db") as conn:
        sql_statement = """
        SELECT line_items.line_item_id, line_items.quantity, products.product_id,
               products.product_name, products.price
        FROM line_items
        JOIN products
        ON line_items.product_id = products.product_id
        """

        df = pd.read_sql_query(sql_statement, conn)

        print("\nFirst 5 rows from SQL query:")
        print(df.head())

        df["total"] = df["quantity"] * df["price"]

        print("\nFirst 5 rows with total column:")
        print(df.head())

        summary_df = df.groupby("product_id").agg({
            "line_item_id": "count",
            "total": "sum",
            "product_name": "first"
        })

        print("\nFirst 5 rows of grouped summary:")
        print(summary_df.head())

        summary_df = summary_df.sort_values("product_name")

        summary_df.to_csv("order_summary.csv")

        print("\norder_summary.csv created successfully.")

except sqlite3.Error as e:
    print(f"Database error: {e}")