import psycopg2

conn = psycopg2.connect(host = "localhost", port = "5432" ,user ="postgres",password = "C0717824020" ,dbname ="flower_db")

cur = conn.cursor()

# displaying products
def display_products():
    cur.execute("select * from products")
    products=cur.fetchall()
    return products

products = display_products()
# print(products)

# displaying sales
def display_sales():
    cur.execute("select * from sales")
    sales=cur.fetchall()
    return sales

sales=display_sales()
# print(sales)

# displaying available stock
def available_stock():
    cur.execute("select * from stock")
    available_stock=cur.fetchall()
    return available_stock

stock=available_stock()
# print(stock)

# product insertion
def insert_product(product_values):
    cur.execute(f"insert into products(product_name,buying_price,selling_price)values{product_values}")
    conn.commit()

first_product=('lily',500,350)
# insert_product(first_product)
    
# sales insertion
def insert_sales(sales_values):
    cur.execute(f"insert into sales(pid,quantity)values{sales_values}")
    conn.commit()

first_sale=(7,1)
# insert_sales(first_sale)

# stock insertion
def insert_stock(stock_values):
    cur.execute(f"insert into stock(pid,stock_quantity)values{stock_values}")
    conn.commit()

first_stock=(8,5)
# insert_stock(first_stock)

# remaining stock
def remaining_stock(pid):
    cur.execute(f"select sum(stock_quantity) from stock where pid={pid}")
    total_stock=cur.fetchone()[0] or 0

    cur.execute(f"select sum(quantity) from sales where pid={pid}")
    total_sales=cur.fetchone()[0] or 0

    return total_stock-total_sales

# stock_remaining=remaining_stock(pid)
# print(stock_remaining)

def confirm_user(email):
    cur.execute("select * from users where email = %s",(email,))
    user = cur.fetchone()
    return user 

registered_user =confirm_user('siti@mail.com')
# print(registered_user)

def insert_user(user_information):
    cur.execute(f"insert into users(name,email,phone_number,password)values{user_information}")
    conn.commit()

def profit_per_product():
    cur.execute("""
        select products.product_name as p_name, sum((products.selling_price -products.buying_price)* sales.quantity) as profit from
        products inner join sales on products.id = sales.pid group by(p_name);
    """)
    product_profit = cur.fetchall()
    return product_profit


def sales_per_product():
    cur.execute("""
        select products.product_name as p_name , sum(products.selling_price * sales.quantity) as total_sales from sales
        inner join products on products.id = sales.pid group by(p_name);
    """)
    product_sales = cur.fetchall()
    return product_sales


def profit_per_day():
    cur.execute("""
        select date(sales.created_at) as date , sum((products.selling_price -products.buying_price)* sales.quantity) as profit from
        products inner join sales on products.id = sales.pid group by(date);
    """)
    daily_profit = cur.fetchall()
    return daily_profit


def sales_per_day():
    cur.execute(""" 
        select date(sales.created_at) as date , sum(products.selling_price * sales.quantity) as total_sales from sales
        inner join products on products.id = sales.pid group by(date);
    """)
    daily_sales = cur.fetchall()
    return daily_sales

