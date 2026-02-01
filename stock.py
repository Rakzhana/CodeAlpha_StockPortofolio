stock_prices = {
    "apple": 180,
    "google": 140,
    "amazon": 130,
    "microsoft": 320,
    "tesla": 250
}
total_investment = 0
print("📈 Welcome to Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' to finish\n")
while True:
    stock_name = input("Enter stock name: ").lower()
    if stock_name == "done":
        break
    if stock_name not in stock_prices:
        print("❌ Stock not available. Try again.\n")
        continue
    quantity = int(input("Enter quantity: "))
    investment = stock_prices[stock_name] * quantity
    total_investment += investment
    print(f"✅ Added {quantity} shares of {stock_name}")
    print(f"Investment for this stock: ₹{investment}\n")
print("💰 Total Investment Value: ₹", total_investment)
print("Thank you for using the Stock Portfolio Tracker!")

