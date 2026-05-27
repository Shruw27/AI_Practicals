"""
Practical 6C: Help Desk Management Expert System
Subject: Artificial Intelligence
Description: A rule-based expert system for IT helpdesk that provides
             troubleshooting solutions based on the user's problem description.
"""

# ========================
#   Help Desk Expert System
# ========================

if __name__ == "__main__":
    print("=" * 40)
    print("    Help Desk Expert System")
    print("=" * 40)

    problem = input("\nDescribe your problem: ").lower()

    if "password" in problem:
        print("Solution: Reset your password using 'Forgot Password' option.")
        print("If issue persists, contact IT admin.")

    elif "internet" in problem or "wifi" in problem:
        print("Solution: Restart the router and check cable connections.")
        print("If issue persists, contact your ISP.")

    elif "slow" in problem:
        print("Solution: Close unnecessary applications and clear temp files.")
        print("Consider restarting your computer.")

    elif "system" in problem or "crash" in problem:
        print("Solution: Restart the computer.")
        print("If the problem repeats, run system diagnostics.")

    elif "printer" in problem:
        print("Solution: Check printer connection and paper tray.")
        print("Reinstall printer drivers if needed.")

    else:
        print("A support ticket has been generated for the technical team.")
        print("Ticket ID: HD-" + str(hash(problem) % 10000).zfill(4))
