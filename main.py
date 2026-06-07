from getpass import getpass
from entropy import (
    calculate_entropy,
    get_strength
)
from breach_checker import (
    check_breach
)
from database import (
    save_log
)
from report import (
    generate_report
)
COMMON_PASSWORDS = [
    "password",
    "123456",
    "qwerty",
    "abc123"
]
def detect_common_patterns(password):
    if password.lower() in COMMON_PASSWORDS:
        return True
    if len(set(password)) == 1:
        return True
    return False
def main():
    print("\nPassword Strength Analyzer\n")
    password = input("Enter Password: ")
    entropy = calculate_entropy(password)
    strength = get_strength(entropy)
    breached = check_breach(password)
    common_pattern = detect_common_patterns(password)
    if common_pattern:
        strength = "Weak"
    breach_status = (
        "Breached"
        if breached
        else "Safe"
    )
    save_log(
        entropy,
        strength,
        breach_status
    )
    generate_report(
        password,
        entropy,
        strength,
        breach_status
    )
if __name__ == "__main__":
    main()