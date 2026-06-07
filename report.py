def generate_report(
        password,
        entropy,
        strength,
        breach_status):
    recommendations = []
    if len(password) < 12:
        recommendations.append(
            "Increase password length."
        )
    if not any(c.isupper() for c in password):
        recommendations.append(
            "Add uppercase letters."
        )
    if not any(c.isdigit() for c in password):
        recommendations.append(
            "Add numbers."
        )
    if not any(not c.isalnum() for c in password):
        recommendations.append(
            "Add special characters."
        )
    if breach_status == "Breached":
        recommendations.append(
            "Change password immediately."
        )
    print("\n")
    print("=" * 40)
    print("PASSWORD SECURITY REPORT")
    print("=" * 40)
    print(f"Entropy Score : {entropy}")
    print(f"Strength      : {strength}")
    print(f"Breach Status : {breach_status}")
    print("\nRecommendations:")
    if recommendations:
        for rec in recommendations:
            print(f"- {rec}")
    else:
        print("- Excellent password security.")