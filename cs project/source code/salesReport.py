# 📊Generates sales analytics, top items report, and exports data to CSV format
import databaseManager as db
import csv
from datetime import datetime, date

def recordSale(amount):
    today = date.today()
    if db.updateSales(today, amount): print(f"Sales recorded: Rs.{amount:.2f}")

def showTodaySales():
    today = date.today()
    sales = db.fetchTodaySales(today)
    print("\n" + "="*50)
    print("📅 TODAY'S SALES 📅".center(50))
    print("="*50)
    print(f"📆 Date: {today}")
    print(f"💰 Total Sales: Rs.{sales:.2f}")
    print("="*50)

def showAllSales():
    sales = db.fetchAllSales()
    if not sales:
        print("\n❌ No sales records found!")
        return
    print("\n" + "="*60)
    print("📊 ALL SALES RECORDS 📊".center(60))
    print("="*60)
    print(f"{'Date':<28} {'Sales':<25}")
    print("-"*60)
    total = 0.0
    for record in sales:
        saleDate, amount = record
        print(f"{str(saleDate):<28} Rs.{float(amount):<23.2f}")
        total += float(amount)
    print("-"*60)
    print(f"{'💰 TOTAL SALES:':<28} Rs.{total:<23.2f}")
    print("="*60)

def showTopItems():
    items = db.fetchTopItems()
    if not items:
        print("\n❌ No data available!")
        return
    print("\n" + "="*70)
    print("🏆 TOP SELLING ITEMS 🏆".center(70))
    print("="*70)
    print(f"{'Item':<35} {'Quantity':<15} {'Revenue':<15}")
    print("-"*70)
    for item in items:
        name, qty, revenue = item
        print(f"{name[:32]:<35} {qty:<15} Rs.{float(revenue):<13.2f}")
    print("="*70)

def exportToCSV():
    sales = db.fetchAllSales()
    if not sales:
        print("\n❌ No data to export!")
        return
    filename = input("\n📝 Enter filename with extension (e.g., sales.csv): ").strip()
    if not filename: filename = f"Sales_{datetime.now().strftime('%Y%m%d')}.csv"
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Sales Amount (Rs.)', 'Day'])
            for record in sales: 
                sale_date = record[0]
                day_name = sale_date.strftime('%A') if hasattr(sale_date, 'strftime') else 'N/A'
                writer.writerow([str(sale_date), "{:.2f}".format(float(record[1])), day_name])
            writer.writerow([])
            writer.writerow(['Report Generated On', datetime.now().strftime('%Y-%m-%d %H:%M:%S'), ''])
        print(f"\n✅ Sales report exported successfully!")
        print(f"📄 Filename: {filename}")
    except Exception as e: print(f"❌ Error: {e}")

def saveFeedback():
    print("\n" + "="*50)
    print("⭐ CUSTOMER FEEDBACK ⭐".center(50))
    print("="*50)
    print("\n🍽️ Rate our FOOD (1-5 stars): ", end='')
    try:
        food = int(input())
        food = 3 if food < 1 or food > 5 else food
    except: food = 3
    print("👨‍🍳 Rate our SERVICE (1-5 stars): ", end='')
    try:
        service = int(input())
        service = 3 if service < 1 or service > 5 else service
    except: service = 3
    comments = input("\n💬 Your comments (optional): ").strip()
    filename = input("📝 Enter filename with extension (e.g., feedback.txt): ").strip()
    if not filename: filename = "feedback.txt"
    save = input("💾 Save feedback to file? (y/n): ").lower()
    if save == 'y':
        try:
            with open(filename, "a", encoding='utf-8') as f:
                f.write(f"\n{'='*50}\n")
                f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
                f.write(f"Food Rating: {'⭐' * food} ({food}/5)\n")
                f.write(f"Service Rating: {'⭐' * service} ({service}/5)\n")
                if comments: f.write(f"Comments: {comments}\n")
                f.write(f"{'='*50}\n")
            print("\n✅ Feedback saved successfully!")
        except Exception as e: print(f"❌ Error: {e}")
    print("\n" + "="*50)
    print("✅ THANK YOU FOR YOUR FEEDBACK! ✅".center(50))
    print("="*50)