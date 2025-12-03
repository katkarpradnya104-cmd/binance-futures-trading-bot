import os
from dotenv import load_dotenv
from basic_bot import BasicBot

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

bot = BasicBot(API_KEY, API_SECRET)

def get_valid_input(prompt, valid_values):
    while True:
        value = input(prompt).strip().upper()
        if value in valid_values:
            return value
        print(f"Invalid input. Valid options: {valid_values}")

def main():
    print("\n=== Binance Futures Testnet Trading Bot ===\n")

    symbol = input("Enter symbol (e.g., BTCUSDT): ").upper()

    order_type = get_valid_input(
        "Order type (MARKET / LIMIT): ",
        ["MARKET", "LIMIT"]
    )

    side = get_valid_input(
        "Side (BUY / SELL): ",
        ["BUY", "SELL"]
    )

    quantity = float(input("Quantity: "))

    # ---- MARKET ORDER ----
    if order_type == "MARKET":
        try:
            result = bot.place_market_order(symbol, side, quantity)
            print("\nOrder Sent!")
            print(result)
        except Exception as e:
            print(f"Error placing market order: {e}")

    # ---- LIMIT ORDER ----
    elif order_type == "LIMIT":
        price = float(input("Limit Price: "))

        try:
            result = bot.place_limit_order(symbol, side, quantity, price)
            print("\nOrder Sent!")
            print(result)
        except Exception as e:
            print(f"Error placing limit order: {e}")

if __name__ == "__main__":
    main()
