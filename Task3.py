# Stock Portfolio Tracker

# Dictionary of stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 200,
    "GOOGLE": 150,
    "AMZN": 170
}

total = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:

    stock = input("\nEnter Stock Name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:

        quantity = int(input("Enter Quantity: "))

        investment = stocks[stock] * quantity

        print("Price of", stock, "=", stocks[stock])
        print("Investment =", investment)

        total += investment

    else:
        print("Stock not available!")

# Calculate and display total investment
print("\n==============================")
print("Total Investment = $", total)
print("==============================")

# Save result in a text file
file = open("portfolio.txt", "w")

file.write("Total Investment = $" + str(total))

file.close()

print("Portfolio saved in portfolio.txt")