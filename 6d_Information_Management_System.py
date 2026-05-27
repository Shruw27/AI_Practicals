"""
Practical 6D: Information Management Expert System
Subject: Artificial Intelligence
Description: A menu-driven expert system for managing and retrieving
             information about students and staff.
"""

# ========================
#  Information Management
# ========================

if __name__ == "__main__":
    print("=" * 45)
    print("    Information Management System")
    print("=" * 45)

    while True:

        print("\n--- Menu ---")
        print("1. Student Information")
        print("2. Staff Information")
        print("3. Department Information")
        print("4. Exit")

        choice = input("\nEnter choice (1-4): ")

        if choice == '1':
            print("\n[Student Records]")
            print("Student records are available in the database.")
            print("Contact admin office for detailed records.")

        elif choice == '2':
            print("\n[Staff Records]")
            print("Staff records are available in the database.")
            print("Contact HR department for detailed records.")

        elif choice == '3':
            print("\n[Department Records]")
            print("Department information is available.")
            print("Contact the respective HOD for details.")

        elif choice == '4':
            print("\nSystem Closed. Goodbye!")
            break

        else:
            print("\nInvalid Choice! Please enter 1-4.")
