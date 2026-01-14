# 💰Calculates order totals with taxes, service charges, discounts, and promotional offers
import config

def calculateCharges(subtotal):
    tax = (subtotal * config.GST_RATE) / 100
    service = (subtotal * config.SERVICE_CHARGE) / 100
    discount = (subtotal * config.DISCOUNT_RATE / 100) if subtotal >= config.DISCOUNT_THRESHOLD else 0.0
    return tax, service, discount

def offerFreeItem():
    print("\n" + "="*50)
    print("🎁 SPECIAL OFFER! 🎁".center(50))
    print("="*50)
    print("\n🎉 Congratulations! You get a FREE item!")
    print("\n1. 🍟 French Fries (Worth Rs.80)")
    print("2. 🥤 Cold Drink (Worth Rs.50)")
    print("3. ❌ No thanks")
    choice = input("\n👉 Select (1-3): ").strip()
    if choice == '1':
        print("\n✅ FREE French Fries added to your order!")
        return (0, "French Fries (FREE)", 1, 0.0, 0.0)
    elif choice == '2':
        print("\n✅ FREE Cold Drink added to your order!")
        return (0, "Cold Drink (FREE)", 1, 0.0, 0.0)
    else: print("\n👍 Thank you!")
    return None

def takeOrder(getItemFunc):
    items = []
    subtotal = 0.0
    print("\n" + "="*50)
    print("🛒 NEW ORDER 🛒".center(50))
    print("="*50)
    print("\n💡 Tips:")
    print("   • Orders above Rs.500 get 10% OFF!")
    print("   • Orders above Rs.300 get FREE item!")
    print("   • Enter 0 to finish ordering")
    print("-"*50)
    while True:
        try:
            itemId = int(input("\n🆔 Item ID (0 to finish): "))
            if itemId == 0: break
            qty = int(input("🔢 Quantity: "))
            if qty <= 0:
                print("❌ Quantity must be positive!")
                continue
            item = getItemFunc(itemId)
            if not item:
                print("❌ Invalid Item ID!")
                continue
            name, price = item[1], float(item[2])
            total = price * qty
            items.append((itemId, name, qty, price, total))
            subtotal += total
            print(f"\n✅ Added: {name} x {qty} = Rs.{total:.2f}")
            print(f"💵 Current Total: Rs.{subtotal:.2f}")
            more = input("\n➕ Add more items? (y/n): ").lower()
            if more != 'y': break
        except ValueError: print("\n❌ Please enter valid numbers only!")
        except Exception as e: print(f"\n❌ Error: {e}")
    if subtotal >= config.FREE_ITEM_THRESHOLD and items:
        free = offerFreeItem()
        if free: items.append(free)
    tax, service, discount = calculateCharges(subtotal)
    grandTotal = subtotal + tax + service - discount
    if discount > 0: print(f"\n🎉 Special Discount Applied: {config.DISCOUNT_RATE}% OFF!")
    return items, subtotal, tax, service, discount, grandTotal

def showSummary(items, subtotal, tax, service, discount, total):
    if not items:
        print("\n❌ No items in order!")
        return False
    print("\n" + "="*70)
    print("📋 ORDER SUMMARY 📋".center(70))
    print("="*70)
    print(f"{'Item':<35} {'Qty':<6} {'Price':<12} {'Total':<12}")
    print("-"*70)
    for item in items:
        _, name, qty, price, itemTotal = item
        print(f"{name[:32]:<35} {qty:<6} Rs.{price:<10.2f} Rs.{itemTotal:<10.2f}")
    print("-"*70)
    print(f"{'Subtotal:':<54} Rs.{subtotal:>12.2f}")
    print(f"{'GST (5%):':<54} Rs.{tax:>12.2f}")
    print(f"{'Service (2%):':<54} Rs.{service:>12.2f}")
    if discount > 0: print(f"{'Discount (10%):':<54} -Rs.{discount:>11.2f}")
    print("="*70)
    print(f"{'💰 GRAND TOTAL:':<54} Rs.{total:>12.2f}")
    print("="*70)
    return input("\n✅ Confirm this order? (y/n): ").lower() == 'y'