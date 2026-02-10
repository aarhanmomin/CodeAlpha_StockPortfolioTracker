print("===================================")
print("      STOCK PORTFOLIO TRACKER")
print("===================================")

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total_investment = 0
portfolio = []

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not found!")
        continue

    quantity = int(input("Enter quantity: "))

    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    portfolio.append((stock, quantity, investment))

    print(f"✅ Added {stock} | Investment: ₹{investment}")

print("\n==============================")
print("PORTFOLIO SUMMARY")
print("==============================")

for item in portfolio:
    print(f"Stock: {item[0]} | Quantity: {item[1]} | Value: ₹{item[2]}")

print("\nTotal Investment Value: ₹", total_investment)
print("\nThank you for using Stock Portfolio Tracker!")
