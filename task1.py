#!/usr/bin/env python3
"""Password Strength Checker.

Evaluates a password on length, character variety, common-password use,
repetition and sequences, then classifies it and gives feedback.

Usage:
    python password_strength.py              # prompts securely (input hidden)
    python password_strength.py --demo       # runs sample passwords
"""

import getpass
import math
import re
import string
import sys

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty", "abc123",
    "password1", "111111", "iloveyou", "admin", "welcome", "letmein",
    "monkey", "dragon", "football", "login", "passw0rd", "qwerty123",
    "1q2w3e4r", "sunshine", "princess", "master", "hello", "freedom",
}

SEQUENCES = [
    string.ascii_lowercase,
    string.digits,
    "qwertyuiop", "asdfghjkl", "zxcvbnm",
]

LEVELS = [
    (0, "Very Weak"),
    (30, "Weak"),
    (50, "Fair"),
    (70, "Strong"),
    (88, "Very Strong"),
]


def has_sequence(password: str, run: int = 4) -> bool:
    """True if password has `run`+ consecutive characters from a known
    sequence (abcd, 1234, qwer), forwards or backwards."""
    lowered = password.lower()
    for seq in SEQUENCES:
        for s in (seq, seq[::-1]):
            for i in range(len(s) - run + 1):
                if s[i:i + run] in lowered:
                    return True
    return False


def estimate_entropy(password: str) -> float:
    """Rough entropy in bits based on character pool size and length."""
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[^A-Za-z0-9]", password):
        pool += 32
    return len(password) * math.log2(pool) if pool else 0.0


def evaluate(password: str) -> dict:
    """Return score (0-100), level, entropy and feedback for a password."""
    feedback = []
    score = 0

    # --- Length (up to 40 points) ---
    n = len(password)
    if n < 8:
        feedback.append(f"Too short ({n} characters). Use at least 12.")
        score += n * 2
    elif n < 12:
        feedback.append("Length is acceptable, but 12+ characters is much safer.")
        score += 20
    elif n < 16:
        score += 30
    else:
        score += 40

    # --- Character variety (up to 40 points, 10 each) ---
    checks = [
        (r"[a-z]", "Add lowercase letters."),
        (r"[A-Z]", "Add uppercase letters."),
        (r"\d", "Add numbers."),
        (r"[^A-Za-z0-9]", "Add special characters (e.g. ! @ # $ % ^ & *)."),
    ]
    for pattern, tip in checks:
        if re.search(pattern, password):
            score += 10
        else:
            feedback.append(tip)

    # --- Bonus for variety of unique characters (up to 20 points) ---
    if n:
        unique_ratio = len(set(password)) / n
        score += int(unique_ratio * 20)

    # --- Penalties ---
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("This is a very common password. Avoid it entirely.")
        score = min(score, 10)
    elif any(c in password.lower() for c in COMMON_PASSWORDS if len(c) >= 6):
        feedback.append("Contains a common password or word. Avoid predictable words.")
        score -= 15

    if re.search(r"(.)\1{2,}", password):
        feedback.append("Avoid repeating the same character 3+ times (e.g. 'aaa').")
        score -= 10

    if has_sequence(password):
        feedback.append("Avoid sequences like 'abcd', '1234' or 'qwer'.")
        score -= 10

    if re.fullmatch(r"[A-Za-z]+\d{1,4}[^A-Za-z0-9]?", password):
        feedback.append("Pattern 'word + digits' is easy to guess. Mix characters throughout.")
        score -= 10

    score = max(0, min(100, score))
    level = [name for threshold, name in LEVELS if score >= threshold][-1]

    if not feedback:
        feedback.append("Great job! Use a unique password for every account "
                        "and consider a password manager.")

    return {
        "score": score,
        "level": level,
        "entropy_bits": round(estimate_entropy(password), 1),
        "feedback": feedback,
    }


def report(password: str) -> None:
    result = evaluate(password)
    bar_len = result["score"] // 5
    bar = "#" * bar_len + "-" * (20 - bar_len)
    print(f"\nStrength : {result['level']}")
    print(f"Score    : {result['score']}/100  [{bar}]")
    print(f"Entropy  : ~{result['entropy_bits']} bits")
    print("Feedback :")
    for item in result["feedback"]:
        print(f"  - {item}")


def main() -> None:
    if "--demo" in sys.argv:
        for pw in ["password", "abc123", "Summer2024", "Tr0ub4dor&3",
                   "correct-Horse-battery-9Staple!"]:
            print(f"\n=== Testing: {pw!r} ===", end="")
            report(pw)
        return

    print("Password Strength Checker (input is hidden; press Ctrl+C to quit)")
    try:
        while True:
            pw = getpass.getpass("\nEnter a password to test: ")
            if not pw:
                print("Please enter a password.")
                continue
            report(pw)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()