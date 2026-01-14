# 🗄️database layer providing CRUD operations for menu, orders, and sales data
import mysql.connector
from mysql.connector import Error
import config

def getConnection():
    try:
        connection = mysql.connector.connect(host=config.DB_HOST, user=config.DB_USER, password=config.DB_PASSWORD, database=config.DB_NAME)
        return connection
    except Error as e:
        print(f"❌ Database Error: {e}")
        print("💡 Make sure MySQL is running and credentials are correct!")
        return None

def fetchAllItems():
    conn = getConnection()
    if not conn: return []
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT item_id, item_name, price, category FROM menu ORDER BY item_id")
        items = cursor.fetchall()
        return items
    except Error as e:
        print(f"❌ Error: {e}")
        return []
    finally: conn.close()

def fetchItemById(itemId):
    conn = getConnection()
    if not conn: return None
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT item_id, item_name, price, category FROM menu WHERE item_id = %s", (itemId,))
        return cursor.fetchone()
    except Error as e:
        print(f"❌ Error: {e}")
        return None
    finally: conn.close()

def searchItems(searchTerm):
    conn = getConnection()
    if not conn: return []
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT item_id, item_name, price, category FROM menu WHERE LOWER(item_name) LIKE LOWER(%s)", (f"%{searchTerm}%",))
        return cursor.fetchall()
    except Error as e:
        print(f"❌ Error: {e}")
        return []
    finally: conn.close()

def fetchByCategory(category):
    conn = getConnection()
    if not conn: return []
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT item_id, item_name, price, category FROM menu WHERE category = %s", (category,))
        return cursor.fetchall()
    except Error as e:
        print(f"❌ Error: {e}")
        return []
    finally: conn.close()

def insertOrder(orderDate, totalAmount):
    conn = getConnection()
    if not conn: return None
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO orders (order_date, total_amount) VALUES (%s, %s)", (orderDate, totalAmount))
        conn.commit()
        return cursor.lastrowid
    except Error as e:
        print(f"❌ Error: {e}")
        return None
    finally: conn.close()

def insertOrderDetail(orderId, itemId, quantity, itemTotal):
    conn = getConnection()
    if not conn: return False
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO order_details (order_id, item_id, quantity, item_total) VALUES (%s, %s, %s, %s)", (orderId, itemId, quantity, itemTotal))
        conn.commit()
        return True
    except Error as e:
        print(f"❌ Error: {e}")
        return False
    finally: conn.close()

def fetchOrderById(orderId):
    conn = getConnection()
    if not conn: return None
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT order_id, order_date, total_amount FROM orders WHERE order_id = %s", (orderId,))
        return cursor.fetchone()
    except Error as e:
        print(f"❌ Error: {e}")
        return None
    finally: conn.close()

def fetchOrderItems(orderId):
    conn = getConnection()
    if not conn: return []
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT m.item_name, od.quantity, m.price, od.item_total FROM order_details od JOIN menu m ON od.item_id = m.item_id WHERE od.order_id = %s", (orderId,))
        return cursor.fetchall()
    except Error as e:
        print(f"❌ Error: {e}")
        return []
    finally: conn.close()

def updateSales(saleDate, amount):
    conn = getConnection()
    if not conn: return False
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT total_sales FROM sales WHERE sale_date = %s", (saleDate,))
        result = cursor.fetchone()
        if result:
            newTotal = float(result[0]) + amount
            cursor.execute("UPDATE sales SET total_sales = %s WHERE sale_date = %s", (newTotal, saleDate))
        else: cursor.execute("INSERT INTO sales (sale_date, total_sales) VALUES (%s, %s)", (saleDate, amount))
        conn.commit()
        return True
    except Error as e:
        print(f"❌ Error: {e}")
        return False
    finally: conn.close()

def fetchAllSales():
    conn = getConnection()
    if not conn: return []
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT sale_date, total_sales FROM sales ORDER BY sale_date DESC")
        return cursor.fetchall()
    except Error as e:
        print(f"❌ Error: {e}")
        return []
    finally: conn.close()

def fetchTodaySales(today):
    conn = getConnection()
    if not conn: return 0.0
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT total_sales FROM sales WHERE sale_date = %s", (today,))
        result = cursor.fetchone()
        return float(result[0]) if result else 0.0
    except Error as e:
        print(f"❌ Error: {e}")
        return 0.0
    finally: conn.close()

def fetchTopItems():
    conn = getConnection()
    if not conn: return []
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT m.item_name, SUM(od.quantity) as qty, SUM(od.item_total) as revenue FROM order_details od JOIN menu m ON od.item_id = m.item_id GROUP BY od.item_id, m.item_name ORDER BY qty DESC LIMIT 5")
        return cursor.fetchall()
    except Error as e:
        print(f"❌ Error: {e}")
        return []
    finally: conn.close()