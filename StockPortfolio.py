stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total_investment = 0

print("Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stocks.keys()))

while True:
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("Stock not found.")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    portfolio[stock_name] = quantity

for stock, quantity in portfolio.items():
    stock_value = stocks[stock] * quantity
    total_investment += stock_value

    print(f"{stock} -> Price: ${stocks[stock]} | Quantity: {quantity} | Total: ${stock_value}")

print("\n Total Investment Value: $", total_investment)

save = input("\nDo you want to save the result in a file? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio.txt", "w")

    file.write("Stock Portfolio Summary\n")
    file.write("-------------------------\n")

    for stock, quantity in portfolio.items():
        stock_value = stocks[stock] * quantity
        file.write(f"{stock} -> Quantity: {quantity}, Total: ${stock_value}\n")

    file.write(f"\nTotal Investment Value: ${total_investment}")

    file.close()

    print("Portfolio saved in portfolio.txt")