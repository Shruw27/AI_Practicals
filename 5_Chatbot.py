"""
Practical 5: Customer Service Chatbot
Subject: Artificial Intelligence
Description: Implement a simple rule-based chatbot for customer service
             that responds to common queries about products, prices,
             delivery, and payment methods.
"""

# ========================
#    Chatbot
# ========================

if __name__ == "__main__":
    print("=" * 40)
    print("  Welcome to Customer Support Chatbot")
    print("=" * 40)
    print("Type 'bye' to exit\n")

    while True:

        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hello! How can I help you?")

        elif "product" in user:
            print("Bot: We provide laptops, mobiles and accessories.")

        elif "price" in user:
            print("Bot: Prices depend on the product you choose.")

        elif "delivery" in user:
            print("Bot: Delivery takes 3 to 5 working days.")

        elif "payment" in user:
            print("Bot: We accept UPI, Cards and Cash on Delivery.")

        elif "return" in user:
            print("Bot: Return policy is valid for 7 days after delivery.")

        elif "warranty" in user:
            print("Bot: We provide 1 year manufacturer warranty.")

        elif user == "bye":
            print("Bot: Thank you! Visit again.")
            break

        else:
            print("Bot: Sorry, I did not understand. Try asking about products, price, delivery, or payment.")
