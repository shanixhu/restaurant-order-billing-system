# 🎯Main application controller orchestrating user interactions and system workflows
import menuManager as menu
import orderCalculator as order
import billGenerator as bill
import salesReport as sales
import databaseManager as db
from datetime import date

def showWelcome():
    print("\n" + "="*70)
    print("🍽️  RESTAURANT BILLING SYSTEM 🍽️".center(70))
    print("="*70)
    print("\n✨ Welcome to Our Digital Restaurant Management System ✨".center(70))
    print("We're delighted to serve you! 😊".center(70))
    print("\n" + "="*70)
    print("🎉 TODAY'S SPECIAL OFFERS 🎉".center(70))
    print("="*70)
    print("💰 Get 10% OFF on bills above Rs.500!".center(70))
    print("🎁 FREE Gift on orders above Rs.300!".center(70))
    print("="*70 + "\n")

def showMainMenu():
    print("\n" + "="*50)
    print("📋 MAIN MENU 📋".center(50))
    print("="*50)
    print("1. 📖 View Menu\n2. 🛒 Place Order\n3. 🧾 Generate Bill")
    print("4. 📊 Sales Reports\n5. 🔍 Search Menu\n6. ⭐ Customer Feedback\n7. 🚪 Exit")
    print("="*50)

def handleMenu():
    while True:
        print("\n" + "="*40)
        print("📖 MENU OPTIONS 📖".center(40))
        print("="*40)
        print("1. 📋 Full Menu\n2. 🗂️  Category Menu\n3. ↩️  Back")
        print("="*40)
        choice = input("\n👉 Choice: ").strip()
        if choice == '1': menu.showFullMenu()
        elif choice == '2': menu.showByCategory()
        elif choice == '3': break
        else: print("❌ Invalid choice!")

def saveOrder(items, total):
    try:
        today = date.today()
        orderId = db.insertOrder(today, total)
        if orderId:
            for item in items:
                itemId, name, qty, price, itemTotal = item
                if "FREE" not in name: db.insertOrderDetail(orderId, itemId, qty, itemTotal)
            return orderId
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def handleOrder():
    try:
        view = input("\n💡 View menu first? (y/n): ").lower()
        if view == 'y': menu.showFullMenu()
        items, subtotal, tax, service, discount, total = order.takeOrder(db.fetchItemById)
        if not items:
            print("\n⚠️  No items ordered!")
            return
        confirmed = order.showSummary(items, subtotal, tax, service, discount, total)
        if not confirmed:
            print("\n❌ Order cancelled!")
            return
        print("\n⏳ Processing your order...")
        orderId = saveOrder(items, total)
        if orderId:
            print("\n" + "="*50)
            print("✅ ORDER PLACED SUCCESSFULLY! ✅".center(50))
            print("="*50)
            print(f"🆔 Order ID: #{orderId}")
            print(f"💵 Total Amount: Rs.{total:.2f}")
            print("\n🎉 Thank you for your order! 🎉".center(50))
            print("="*50)
            sales.recordSale(total)
        else: print("\n❌ Error saving order!")
    except Exception as e: print(f"❌ Error: {e}")

def handleBill():
    try:
        orderId = int(input("\n🔢 Enter Order ID: "))
        bill.printBill(orderId)
        save = input("\n💾 Save bill to file? (y/n): ").lower()
        if save == 'y': bill.saveBill(orderId)
    except ValueError: print("❌ Invalid Order ID! Please enter numbers only.")
    except Exception as e: print(f"❌ Error: {e}")

def handleReports():
    while True:
        print("\n" + "="*40)
        print("📊 SALES REPORTS 📊".center(40))
        print("="*40)
        print("1. 📅 Today's Sales\n2. 📋 All Sales\n3. 🏆 Top Items\n4. 💾 Export CSV\n5. ↩️  Back")
        print("="*40)
        choice = input("\n👉 Choice: ").strip()
        if choice == '1': sales.showTodaySales()
        elif choice == '2': sales.showAllSales()
        elif choice == '3': sales.showTopItems()
        elif choice == '4': sales.exportToCSV()
        elif choice == '5': break
        else: print("❌ Invalid choice!")

def main():
    showWelcome()
    while True:
        try:
            showMainMenu()
            choice = input("\nEnter choice: ").strip()
            if choice == '1': handleMenu()
            elif choice == '2': handleOrder()
            elif choice == '3': handleBill()
            elif choice == '4': handleReports()
            elif choice == '5': menu.searchMenu()
            elif choice == '6': sales.saveFeedback()
            elif choice == '7':
                print("\n" + "="*50)
                print("THANK YOU FOR USING OUR SYSTEM 💞!".center(50))
                print("="*50)
                print("Please visit again ✨!".center(50))
                print("="*50)
                break
            else: print("\n❌ Invalid choice!")
            if choice != '7': input("\n⏎ Press Enter to continue...")
        except KeyboardInterrupt:
            print("\n\n⚠️  Program interrupted!")
            break
        except Exception as e: print(f"\n❌ Error: {e}")

# main
main()