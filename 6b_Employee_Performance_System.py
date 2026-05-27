"""
Practical 6B: Employee Performance Evaluation Expert System
Subject: Artificial Intelligence
Description: A rule-based expert system that evaluates employee performance
             based on work score and attendance percentage.
"""

# ========================
#   Employee Evaluation
# ========================

if __name__ == "__main__":
    print("=" * 45)
    print("  Employee Performance Evaluation System")
    print("=" * 45)

    work = int(input("\nEnter work score (out of 100): "))
    attendance = int(input("Enter attendance percentage: "))

    print(f"\nWork Score: {work}/100")
    print(f"Attendance: {attendance}%")
    print("-" * 30)

    if work >= 80 and attendance >= 75:
        print("Rating: ★★★★★ Excellent Performance")
        print("Recommendation: Eligible for promotion.")

    elif work >= 60 and attendance >= 60:
        print("Rating: ★★★☆☆ Good Performance")
        print("Recommendation: Keep up the good work.")

    elif work >= 40:
        print("Rating: ★★☆☆☆ Average Performance")
        print("Recommendation: Needs improvement in key areas.")

    else:
        print("Rating: ★☆☆☆☆ Poor Performance")
        print("Recommendation: Requires immediate attention and training.")
