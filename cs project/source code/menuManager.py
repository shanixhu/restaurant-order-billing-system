# 📋Handles menu display, category filtering, and item search functionality
import databaseManager as db

def showFullMenu():
    items = db.fetchAllItems()
    if not items:
        print("\n❌ No menu items available!")
        return
    print("\n" + "="*70)
    print("🍽️  RESTAURANT MENU 🍽️".center(70))
    print("="*70)
    print("\n🎉 SPECIAL OFFERS:")
    print("💰 Get 10% OFF on bills above Rs.500!")
    print("🎁 FREE item on orders above Rs.300!")
    print("-"*70)
    print(f"{'ID':<6} {'Item Name':<35} {'Price':<12} {'Category':<15}")
    print("-"*70)
    for item in items:
        itemId, name, price, cat = item
        print(f"{itemId:<6} {name:<35} Rs.{float(price):<10.2f} {cat:<15}")
    print("="*70)

def showByCategory():
    print("\n" + "="*50)
    print("🗂️  SELECT CATEGORY 🗂️".center(50))
    print("="*50)
    categories = {'1': 'Starters', '2': 'Main Course', '3': 'Breads', '4': 'Rice & Biryani', '5': 'Desserts', '6': 'Beverages'}
    for key, val in categories.items(): print(f"{key}. {val}")
    print("7. 📋 View All")
    print("-"*50)
    choice = input("\n👉 Enter choice (1-7): ").strip()
    if choice == '7':
        showFullMenu()
        return
    if choice not in categories:
        print("\n❌ Invalid choice!")
        return
    items = db.fetchByCategory(categories[choice])
    if not items:
        print(f"\n❌ No items in {categories[choice]}!")
        return
    print("\n" + "="*70)
    print(f"🍴 {categories[choice].upper()} MENU 🍴".center(70))
    print("="*70)
    print(f"{'ID':<6} {'Item Name':<35} {'Price':<12}")
    print("-"*70)
    for item in items:
        itemId, name, price, cat = item
        print(f"{itemId:<6} {name:<35} Rs.{float(price):<10.2f}")
    print("="*70)

def searchMenu():
    print("\n" + "="*50)
    print("🔍 SEARCH MENU 🔍".center(50))
    print("="*50)
    term = input("\n👉 Enter item name: ").strip().lower()
    if not term:
        print("\n⚠️  Please enter search term!")
        return
    items = db.searchItems(term)
    if items:
        print("\n" + "="*70)
        print("✅ SEARCH RESULTS ✅".center(70))
        print("="*70)
        print(f"{'ID':<6} {'Item Name':<35} {'Price':<12}")
        print("-"*70)
        for item in items:
            itemId, name, price, cat = item
            print(f"{itemId:<6} {name:<35} Rs.{float(price):<10.2f}")
        print("="*70)
    else:
        print(f"\n❌ No items found matching '{term}'")
        print("\n💡 Suggestions:")
        print("   • Try: Chicken, Paneer, Rice, Naan, etc.")