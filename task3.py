
import re

email = input("Enter email content: ").lower()

risk_score = 0

# Check suspicious keywords
urgent_words = ["urgent", "immediately", "act now", "limited time"]
sensitive_words = ["password", "otp", "bank details", "credit card"]

for word in urgent_words:
    if word in email:
        risk_score += 1

for word in sensitive_words:
    if word in email:
        risk_score += 2

# Check for links
links = re.findall(r'https?://\S+', email)

if links:
    risk_score += 2

# Display result
print("\n--- Email Risk Analysis ---")

if risk_score >= 4:
    print("Risk Level: HIGH")
    print("Warning: This email may be a phishing attempt!")
elif risk_score >= 2:
    print("Risk Level: MEDIUM")
    print("Warning: Be careful with this email.")
else:
    print("Risk Level: LOW")
    print("No major suspicious patterns detected.")
