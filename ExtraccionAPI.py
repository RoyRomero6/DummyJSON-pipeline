from prefect import task, flow
import requests
import pandas as pd
import psycopg2
from Config import POSTGRES_DB, POSTGRES_USER, POSTGRES_PASSWORD, PORT


# 1️⃣ EXTRACCIÓN
@task(retries=3, retry_delay_seconds=5)
def Extraction():
    url = "https://dummyjson.com"

    products = requests.get(f"{url}/products?limit=0").json()["products"]
    users = requests.get(f"{url}/users?limit=0").json()["users"]
    carts = requests.get(f"{url}/carts?limit=0").json()["carts"]

    df_products = pd.DataFrame(products)
    df_users = pd.DataFrame(users)

    return df_products, df_users, carts

# TRANSFORMACIÓN
@task
def Transformation(df_products, df_users, carts):

    # DIM PRODUCT
    dim_product = df_products[[
        "id", "title", "category", "brand", "price", "rating"
    ]].rename(columns={"id": "product_id"})

    # DIM CUSTOMER
    dim_customer = df_users[[
        "id", "gender", "age"
    ]].rename(columns={"id": "customer_id"})

    # DIM SALES (tabla de hechos)
    records = []
    for cart in carts:
        for p in cart["products"]:
            records.append({
                "cart_id": cart["id"],
                "customer_id": cart["userId"],
                "product_id": p["id"],
                "quantity": p["quantity"],
                "price": p["price"],
                "discount_percentage": p["discountPercentage"],
                "discounted_total": p["discountedTotal"]
            })

    dim_sales = pd.DataFrame(records)

    # DIM DATE
    dim_sales["sale_date"] = pd.to_datetime("today").normalize()

    dim_date = (
        dim_sales[["sale_date"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )
    dim_date["date_id"] = dim_date.index + 1

    dim_sales = dim_sales.merge(dim_date, on="sale_date")

    dim_sales = dim_sales[[
        "cart_id",
        "customer_id",
        "product_id",
        "date_id",
        "quantity",
        "price",
        "discount_percentage",
        "discounted_total"
    ]]

    return dim_product, dim_customer, dim_date, dim_sales

#LOAD
@task
def Loading(dim_product, dim_customer, dim_date, dim_sales):

    conn = psycopg2.connect(
        host="localhost",
        database=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD,
        port=PORT
    )
    cursor = conn.cursor()

    # 🔥 Orden correcto por FK (tu naming)
    cursor.execute("""
        TRUNCATE TABLE
            dim_sales,
            dim_product,
            dim_customer,
            dim_date
        RESTART IDENTITY;
    """)

    # DIM DATE
    for _, row in dim_date.iterrows():
        cursor.execute("""
            INSERT INTO dim_date (date_id, sale_date)
            VALUES (%s, %s)
            ON CONFLICT (date_id)
            DO UPDATE SET sale_date = EXCLUDED.sale_date;
        """, (
            int(row["date_id"]),
            row["sale_date"]
        ))

    # DIM PRODUCT
    for _, row in dim_product.iterrows():
        cursor.execute("""
            INSERT INTO dim_product
            (product_id, title, category, brand, price, rating)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (product_id)
            DO UPDATE SET
                title = EXCLUDED.title,
                category = EXCLUDED.category,
                brand = EXCLUDED.brand,
                price = EXCLUDED.price,
                rating = EXCLUDED.rating;
        """, (
            int(row["product_id"]),
            row["title"],
            row["category"],
            row["brand"],
            float(row["price"]),
            float(row["rating"])
        ))

    # DIM CUSTOMER
    for _, row in dim_customer.iterrows():
        cursor.execute("""
            INSERT INTO dim_customer
            (customer_id, gender, age)
            VALUES (%s, %s, %s)
            ON CONFLICT (customer_id)
            DO UPDATE SET
                gender = EXCLUDED.gender,
                age = EXCLUDED.age;
        """, (
            int(row["customer_id"]),
            row["gender"],
            int(row["age"])
        ))

    # DIM SALES
    for _, row in dim_sales.iterrows():
        cursor.execute("""
            INSERT INTO dim_sales
            (cart_id, customer_id, product_id, date_id,
             quantity, price, discount_percentage, discounted_total)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (cart_id, product_id)
            DO UPDATE SET
                quantity = EXCLUDED.quantity,
                price = EXCLUDED.price,
                discount_percentage = EXCLUDED.discount_percentage,
                discounted_total = EXCLUDED.discounted_total;
        """, (
            int(row["cart_id"]),
            int(row["customer_id"]),
            int(row["product_id"]),
            int(row["date_id"]),
            int(row["quantity"]),
            float(row["price"]),
            float(row["discount_percentage"]),
            float(row["discounted_total"])
        ))

    conn.commit()
    cursor.close()
    conn.close()

#FLOW
@flow(name="pipeline_dummyjson_sales")
def etl_dummyjson():
    df_products, df_users, carts = Extraction()
    dim_product, dim_customer, dim_date, dim_sales = Transformation(
        df_products, df_users, carts
    )
    Loading(dim_product, dim_customer, dim_date, dim_sales)


if __name__ == "__main__":
    etl_dummyjson()


    
    
     
