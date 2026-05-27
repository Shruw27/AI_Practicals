"""
Practical 6F: Stock Market Trading Expert System
Subject: Artificial Intelligence
Description: A rule-based expert system that provides stock trading
             suggestions (BUY/SELL/HOLD) based on the current stock price.
"""

# ========================
#   Stock Market Expert
# ========================

if __name__ == "__main__":
    print("=" * 40)
    print("    Stock Market Expert System")
    print("=" * 40)

    price = int(input("\nEnter current stock price (₹): "))

    print(f"\nStock Price: ₹{price}")
    print("-" * 30)

    if price < 100:
        print("📈 Suggestion: BUY")
        print("Reason: Stock is undervalued. Good time to invest.")

    elif price > 200:
        print("📉 Suggestion: SELL")
        print("Reason: Stock is overvalued. Book your profits.")

    elif price > 150:
        print("📊 Suggestion: HOLD (with caution)")
        print("Reason: Stock is moderately high. Watch for trends.")

    else:
        print("📊 Suggestion: HOLD")
        print("Reason: Stock is at a stable price. Monitor closely.")
