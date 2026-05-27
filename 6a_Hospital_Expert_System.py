"""
Practical 6A: Hospital & Medical Facilities Expert System
Subject: Artificial Intelligence
Description: A rule-based expert system that provides basic medical advice
             based on symptoms entered by the user.
"""

# ========================
#   Hospital Expert System
# ========================

if __name__ == "__main__":
    print("=" * 40)
    print("    Hospital Expert System")
    print("=" * 40)

    symptom = input("\nEnter your symptom: ").lower()

    if symptom == "fever":
        print("Diagnosis: You may have a viral infection.")
        print("Advice: Take paracetamol and rest. Consult a doctor if fever persists.")

    elif symptom == "cold":
        print("Diagnosis: Common cold detected.")
        print("Advice: Take rest and drink warm water.")

    elif symptom == "headache":
        print("Diagnosis: Possible causes - stress, dehydration, or lack of sleep.")
        print("Advice: Get proper sleep and stay hydrated.")

    elif symptom == "cough":
        print("Diagnosis: You may have a throat infection.")
        print("Advice: Gargle with warm salt water. Consult a doctor if it persists.")

    else:
        print("Advice: Please consult a doctor for further diagnosis.")
