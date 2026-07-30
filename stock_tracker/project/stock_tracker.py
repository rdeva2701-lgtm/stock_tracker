# Stock Investment Tracker
# A simple command-line program that lets a user build an investment
# portfolio from a hardcoded set of stock prices, then writes a formatted
# report to investment_report.txt.

# Hardcoded dictionary mapping stock symbols to their prices (USD per share).
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 130,
    "META": 510,
}


def display_stocks(prices):
    """Print the available stock symbols and their prices in a table."""
    print("\n===== Available Stocks =====")
    print(f"{'Symbol':<8}{'Price (USD)':>12}")
    print("-" * 20)
    for symbol, price in prices.items():
        print(f"{symbol:<8}{price:>12}")
    print("-" * 20)


def get_valid_symbol(prices):
    """Prompt the user for a stock symbol and validate it.

    Keeps asking until the user enters a known symbol or 'done' to finish.
    Returns the uppercase symbol string, or None when the user is finished.
    """
    while True:
        try:
            entry = input("\nEnter a stock symbol (or 'done' to finish): ").strip()
            if entry.lower() == "done":
                return None
            symbol = entry.upper()
            # Validate the symbol against the known prices dictionary.
            if symbol not in prices:
                print(f"  Invalid symbol '{symbol}'. Please choose from the list above.")
                continue
            return symbol
        except EOFError:
            # Graceful exit if input stream closes unexpectedly.
            return None


def get_quantity():
    """Prompt the user for a positive integer quantity of shares.

    Returns the quantity as an int, or None if the user wants to skip.
    """
    while True:
        try:
            entry = input("Enter quantity of shares: ").strip()
            if entry.lower() == "done":
                return None
            quantity = int(entry)
            if quantity <= 0:
                print("  Quantity must be a positive whole number.")
                continue
            return quantity
        except ValueError:
            # Non-numeric input was entered.
            print("  Please enter a valid whole number.")
        except EOFError:
            return None


def collect_portfolio(prices):
    """Repeatedly ask the user for symbol/quantity pairs and build a portfolio.

    Returns a dictionary mapping symbol -> quantity.
    """
    portfolio = {}
    while True:
        symbol = get_valid_symbol(prices)
        if symbol is None:
            break
        quantity = get_quantity()
        if quantity is None:
            break
        # Accumulate shares if the user picks the same symbol more than once.
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"  Added {quantity} share(s) of {symbol}.")
    return portfolio


def calculate_values(portfolio, prices):
    """Return a list of dicts with symbol, quantity, price, and value for each holding."""
    rows = []
    for symbol, quantity in portfolio.items():
        price = prices[symbol]
        value = price * quantity  # arithmetic: total value for this stock
        rows.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": value,
        })
    return rows


def display_summary(rows):
    """Print a formatted investment summary to the console."""
    print("\n===== Investment Summary =====")
    print(f"{'Symbol':<8}{'Qty':>6}{'Price':>10}{'Value':>12}")
    print("-" * 36)
    total = 0
    for row in rows:
        print(f"{row['symbol']:<8}{row['quantity']:>6}{row['price']:>10}{row['value']:>12}")
        total += row["value"]
    print("-" * 36)
    print(f"{'Total':<8}{'':>6}{'':>10}{total:>12}")
    return total


def save_report(rows, total):
    """Write the formatted investment summary to investment_report.txt."""
    with open("investment_report.txt", "w") as file:
        file.write("===== Investment Report =====\n")
        file.write(f"{'Symbol':<8}{'Qty':>6}{'Price':>10}{'Value':>12}\n")
        file.write("-" * 36 + "\n")
        for row in rows:
            file.write(
                f"{row['symbol']:<8}{row['quantity']:>6}{row['price']:>10}{row['value']:>12}\n"
            )
        file.write("-" * 36 + "\n")
        file.write(f"{'Total':<8}{'':>6}{'':>10}{total:>12}\n")
    print("\nReport saved to investment_report.txt")


def main():
    """Entry point: show stocks, collect a portfolio, summarize, and save."""
    print("Welcome to the Stock Investment Tracker!")

    # Show the user which stocks are available.
    display_stocks(STOCK_PRICES)

    # Gather the user's chosen holdings.
    portfolio = collect_portfolio(STOCK_PRICES)

    if not portfolio:
        print("\nNo stocks selected. Nothing to report.")
        return

    # Compute per-stock values and the overall total.
    rows = calculate_values(portfolio, STOCK_PRICES)
    total = display_summary(rows)

    # Persist the summary to a text file.
    save_report(rows, total)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Allow the user to cancel with Ctrl+C without a traceback.
        print("\n\nProgram cancelled by user.")
    except Exception as err:
        # Catch-all so the program never crashes with a raw stack trace.
        print(f"\nAn unexpected error occurred: {err}")
