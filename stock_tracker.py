# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0

print("===================================")
print("       STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", price)

# Ask how many different stocks the user has
number_of_stocks = int(input("\nHow many stocks do you want to enter? "))

# Store portfolio details
portfolio = []

for i in range(number_of_stocks):

    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        portfolio.append((stock_name, quantity, investment))

        print("Investment added successfully!")

    else:
        print("Stock not available!")

# Display portfolio
print("\n========== YOUR PORTFOLIO ==========")

for stock, quantity, investment in portfolio:

    print("Stock:", stock)
    print("Quantity:", quantity)
    print("Investment:", investment)
    print("--------------------------------")

print("Total Investment:", total_investment)

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")

    for stock, quantity, investment in portfolio:

        file.write(f"{stock} - Quantity: {quantity} - Investment: {investment}\n")

    file.write(f"\nTotal Investment: {total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")