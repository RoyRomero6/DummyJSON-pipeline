--Tabla1
CREATE TABLE IF NOT EXISTS dim_product (
    product_id       INT PRIMARY KEY,
    title            TEXT NOT NULL,
    category         TEXT,
    brand            TEXT,
    price            NUMERIC(10,2),
    rating           NUMERIC(3,2)
);
--Tabla2
CREATE TABLE IF NOT EXISTS dim_customer (
    customer_id  INT PRIMARY KEY,
    gender       VARCHAR(10),
    age          INT
);
--Tabla3
CREATE TABLE IF NOT EXISTS dim_date (
    date_id     INT PRIMARY KEY,
    sale_date   DATE NOT NULL
);
--Tabla4
CREATE TABLE IF NOT EXISTS fact_sales (
    cart_id              INT NOT NULL,
    customer_id          INT NOT NULL,
    product_id           INT NOT NULL,
    date_id              INT NOT NULL,
    quantity             INT,
    price                NUMERIC(10,2),
    discount_percentage  NUMERIC(5,2),
    discounted_total     NUMERIC(10,2),

    CONSTRAINT pk_fact_sales PRIMARY KEY (cart_id, product_id),

    CONSTRAINT fk_sales_customer
        FOREIGN KEY (customer_id)
        REFERENCES dim_customer (customer_id),

    CONSTRAINT fk_sales_product
        FOREIGN KEY (product_id)
        REFERENCES dim_product (product_id),

    CONSTRAINT fk_sales_date
        FOREIGN KEY (date_id)
        REFERENCES dim_date (date_id)
);




