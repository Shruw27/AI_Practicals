"""
Practical 6E: Airline Scheduling Expert System
Subject: Artificial Intelligence
Description: A rule-based expert system that provides flight status
             and scheduling advice based on weather conditions.
"""

# ========================
#   Airline Scheduling
# ========================

if __name__ == "__main__":
    print("=" * 40)
    print("    Airline Scheduling System")
    print("=" * 40)

    weather = input("\nEnter weather condition (clear/rain/fog/storm): ").lower()

    if weather == "clear":
        print("Status: ✅ Flight is ON TIME.")
        print("All operations are running normally.")

    elif weather == "rain":
        print("Status: ⚠️ Flight may be DELAYED by 30-60 minutes.")
        print("Please check the airline website for updates.")

    elif weather == "fog":
        print("Status: ⚠️ Low visibility. Flight may be DELAYED.")
        print("Arrival and departure times may shift.")

    elif weather == "storm":
        print("Status: ❌ Flight CANCELLED due to severe weather.")
        print("Please contact the airline for rebooking.")

    else:
        print("Status: ℹ️ Unknown condition. Please check airport status.")
        print("Contact airport helpline for real-time updates.")
