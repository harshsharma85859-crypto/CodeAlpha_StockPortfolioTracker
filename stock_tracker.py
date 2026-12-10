"""CodeAlpha Task 2: Stock Portfolio Tracker."""

import csv

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135,
}


def get_portfolio():
    """Ask the user for stock names and quantities."""
    portfolio = {}
    print("Available stocks and prices:")
    for name, price in STOCK_PRICES.items():
        print(f"  {name}: ${price}")
    print("\nEnter stock name and quantity. Type 'done' when finished.\n")

    while True:
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("Unknown stock. Choose from:", ", ".join(STOCK_PRICES))
            continue
        try:
            qty = int(input("Quantity: ").strip())
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Quantity must be a positive whole number.")
            continue
        portfolio[name] = portfolio.get(name, 0) + qty
    return portfolio


def calculate(portfolio):
    """Return (rows, total) where rows = [(stock, qty, price, value)]."""
    rows = []
    total = 0
    for name, qty in portfolio.items():
        price = STOCK_PRICES[name]
        value = price * qty
        rows.append((name, qty, price, value))
        total += value
    return rows, total


def show(rows, total):
    print("\n--- Portfolio Summary ---")
    print(f"{'Stock':<8}{'Qty':>6}{'Price':>10}{'Value':>12}")
    for name, qty, price, value in rows:
        print(f"{name:<8}{qty:>6}{price:>10}{value:>12}")
    print("-" * 36)
    print(f"Total investment value: ${total}")


def save(rows, total):
    choice = input("\nSave result to file? (txt/csv/no): ").strip().lower()
    if choice == "txt":
        with open("portfolio.txt", "w") as f:
            for name, qty, price, value in rows:
                f.write(f"{name}: {qty} x ${price} = ${value}\n")
            f.write(f"Total investment value: ${total}\n")
        print("Saved to portfolio.txt")
    elif choice == "csv":
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            writer.writerows(rows)
            writer.writerow(["TOTAL", "", "", total])
        print("Saved to portfolio.csv")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return
    rows, total = calculate(portfolio)
    show(rows, total)
    save(rows, total)


if __name__ == "__main__":
    main()
