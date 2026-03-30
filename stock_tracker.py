def stock_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 2700,
        "AMZN": 3300,
        "MSFT": 300
    }

    portfolio = {}
    total_value = 0

    print(" Stock Portfolio Tracker")

    while True:
        stock = input("Enter stock name (or 'done' to finish): ").upper()
        if stock == "DONE":
            break

        if stock not in stock_prices:
            print(" Stock not available!")
            continue

        quantity = int(input("Enter quantity: "))
        portfolio[stock] = quantity

    print("\n Portfolio Summary:")
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        total_value += value
        print(f"{stock}: {qty} shares = ${value}")

    print(f"\n Total Investment Value: ${total_value}")

    # Save to file
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty}\n")
        file.write(f"Total Value: ${total_value}")

    print(" Saved to portfolio.txt")

stock_tracker()