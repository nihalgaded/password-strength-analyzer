import re


def analyze_password(password: str) -> dict:
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ is stronger).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z).")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers (0-9).")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\[\]~`]", password):
        score += 1
    else:
        feedback.append("Add special characters (such as !, @, #, $).")

    common_weak = {"password", "123456", "12345678", "qwerty", "admin", "letmein", "welcome"}
    if password.lower() in common_weak:
        score = 0
        feedback.append("Avoid common or easily guessed passwords.")

    if score >= 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return {
        "score": score,
        "max_score": 6,
        "strength": strength,
        "feedback": feedback,
    }


def main() -> None:
    print("=== Password Strength Analyzer ===")
    sample = input("Enter a password to test: ").strip()
    result = analyze_password(sample)
    print(f"Strength : {result['strength']} ({result['score']}/{result['max_score']})")
    if result["feedback"]:
        print("Suggestions:")
        for tip in result["feedback"]:
            print(f"- {tip}")
    else:
        print("Great password! No weak patterns detected.")


if __name__ == "__main__":
    main()