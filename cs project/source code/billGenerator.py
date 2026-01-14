# 🧾Creates formatted bills for orders and saves them as text files
import config
import databaseManager as db
from datetime import datetime

def printBill(orderId):
    order = db.fetchOrderById(orderId)
    if not order:
        print(f"\n❌ Order #{orderId} not found!")
        return
    items = db.fetchOrderItems(orderId)
    if not items:
        print(f"\n❌ No items in order #{orderId}!")
        return
    orderDate, total = order[1], float(order[2])
    subtotal = sum(float(item[3]) for item in items)
    tax = (subtotal * config.GST_RATE) / 100
    service = (subtotal * config.SERVICE_CHARGE) / 100
    discount = (subtotal * config.DISCOUNT_RATE / 100) if subtotal >= config.DISCOUNT_THRESHOLD else 0.0
    print("\n⏳ Generating your bill...")
    print("\n" + "="*70)
    print("🧾 RESTAURANT BILL 🧾".center(70))
    print("="*70)
    print(f"🆔 Order ID: #{orderId}")
    print(f"📅 Date: {orderDate}")
    print(f"🕐 Time: {datetime.now().strftime('%I:%M %p')}")
    print("-"*70)
    print(f"{'Item':<35} {'Qty':<6} {'Price':<12} {'Total':<12}")
    print("-"*70)
    for item in items:
        name, qty, price, itemTotal = item
        print(f"{name[:32]:<35} {qty:<6} Rs.{float(price):<10.2f} Rs.{float(itemTotal):<10.2f}")
    print("-"*70)
    print(f"{'Subtotal:':<54} Rs.{subtotal:>12.2f}")
    print(f"{'GST (5%):':<54} Rs.{tax:>12.2f}")
    print(f"{'Service (2%):':<54} Rs.{service:>12.2f}")
    if discount > 0: print(f"{'Discount (10%):':<54} -Rs.{discount:>11.2f}")
    print("="*70)
    print(f"{'💰 TOTAL AMOUNT:':<54} Rs.{total:>12.2f}")
    print("="*70)
    print("\n💳 Payment Methods: Cash | Card | UPI")
    print("🙏 Thank you for dining with us!")
    print("😊 Please visit again!")
    print("="*70)

def saveBill(orderId):
    order = db.fetchOrderById(orderId)
    if not order:
        print("❌ Order not found!")
        return
    items = db.fetchOrderItems(orderId)
    orderDate, total = order[1], float(order[2])
    subtotal = sum(float(item[3]) for item in items)
    filename = f"Bill_{orderId}_{datetime.now().strftime('%Y%m%d')}.txt"
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("RESTAURANT BILL".center(70) + "\n")
            f.write("="*70 + "\n")
            f.write(f"Order ID: #{orderId}\n")
            f.write(f"Date: {orderDate}\n")
            f.write(f"Time: {datetime.now().strftime('%I:%M %p')}\n")
            f.write("-"*70 + "\n")
            for item in items:
                name, qty, price, itemTotal = item
                f.write(f"{name:<35} {qty:<6} Rs.{float(price):<10.2f} Rs.{float(itemTotal):<10.2f}\n")
            f.write("-"*70 + "\n")
            f.write(f"Subtotal: Rs.{subtotal:.2f}\n")
            f.write(f"Total: Rs.{total:.2f}\n")
            f.write("="*70 + "\n")
            f.write("Thank you for dining with us!\n")
            f.write("Please visit again!\n")
        print(f"\n✅ Bill saved successfully!")
        print(f"📄 Filename: {filename}")
    except Exception as e: print(f"❌ Error saving bill: {e}")