# Ticket Classification Experiment - TF-IDF + Logistic Regression vs Keyword Rule
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 40 tickets - Billing 13, Technical 14, Account 13
data = [
    ("My bill amount is double this month", "Billing"),
    ("Payment failed but money deducted from bank", "Billing"),
    ("I did not get GST invoice for last month", "Billing"),
    ("Please change my billing address", "Billing"),
    ("Why is there extra charge in my invoice?", "Billing"),
    ("I want refund for my last payment", "Billing"),
    ("Credit card charged twice for same bill", "Billing"),
    ("My subscription amount increased without notice", "Billing"),
    ("Please send me payment receipt", "Billing"),
    ("Bill shows wrong amount, please check", "Billing"),
    ("I paid but bill still shows due", "Billing"),
    ("Discount coupon not applied on bill", "Billing"),
    ("Please explain charges in my invoice", "Billing"),

    ("App crashes when I try to login", "Technical"),
    ("Website is very slow since yesterday", "Technical"),
    ("I cannot upload file, getting error 500", "Technical"),
    ("Video not playing on mobile app", "Technical"),
    ("Software shows blank screen after update", "Technical"),
    ("Internet connection issue, page not loading", "Technical"),
    ("My laptop is heating and fan is loud", "Technical"),
    ("Error while installing the app", "Technical"),
    ("Buttons are not working in dashboard", "Technical"),
    ("Application freezes during payment page load", "Technical"),
    ("I get network timeout error", "Technical"),
    ("Sound is not coming in online class", "Technical"),
    ("Printer is not printing from system", "Technical"),
    ("Mobile app is crashing again and again", "Technical"),

    ("I want to change my email address", "Account"),
    ("Please update my phone number in account", "Account"),
    ("I forgot my password, how to reset?", "Account"),
    ("My account is locked, please unlock", "Account"),
    ("Change my name in profile from Arun to Arun Kumar", "Account"),
    ("I want to delete my account", "Account"),
    ("Please add new user to my account", "Account"),
    ("My account shows wrong city, please update", "Account"),
    ("I cannot login to my account, OTP not coming", "Account"),
    ("Please deactivate my old account", "Account"),
    ("Update my profile photo in account", "Account"),
    ("My account email is hacked, please help", "Account"),
    ("I want to change account password", "Account"),
]

df = pd.DataFrame(data, columns=["ticket", "label"])
print(df["label"].value_counts())
print(df.head())

# Split 30 train / 10 test
X_train, X_test, y_train, y_test = train_test_split(
    df["ticket"], df["label"], test_size=0.25, random_state=42, stratify=df["label"]
)
print(f"\nTrain size: {len(X_train)}, Test size: {len(X_test)}")

# TF-IDF + Logistic Regression
vectorizer = TfidfVectorizer()
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)

pred = model.predict(X_test_tfidf)
acc = accuracy_score(y_test, pred)
print(f"\n--- TF-IDF + Logistic Regression ---")
print(f"Accuracy: {acc:.2f}")
print("Confusion Matrix:")
print(confusion_matrix(y_test, pred, labels=["Billing", "Technical", "Account"]))
print("\nClassification Report:")
print(classification_report(y_test, pred, labels=["Billing", "Technical", "Account"]))

print("\nMisclassified Tickets (ML Model):")
for ticket, true, p in zip(X_test, y_test, pred):
    if true != p:
        print(f"Ticket: '{ticket}' | True: {true} | Predicted: {p}")

# Simple Keyword Rule Classifier - Baseline
def keyword_classifier(text):
    text = text.lower()
    if any(w in text for w in ["bill", "payment", "invoice", "refund", "charge", "gst", "paid", "discount"]):
        return "Billing"
    elif any(w in text for w in ["app", "crash", "error", "slow", "not working", "loading", "install", "screen", "video"]):
        return "Technical"
    elif any(w in text for w in ["account", "password", "email", "phone", "profile", "login", "otp"]):
        return "Account"
    else:
        return "Technical"

rule_pred = [keyword_classifier(t) for t in X_test]
rule_acc = accuracy_score(y_test, rule_pred)
print(f"\n--- Keyword Rule Classifier ---")
print(f"Accuracy: {rule_acc:.2f}")
print("Confusion Matrix:")
print(confusion_matrix(y_test, rule_pred, labels=["Billing", "Technical", "Account"]))

print("\nMisclassified Tickets (Keyword Rule):")
for ticket, true, p in zip(X_test, y_test, rule_pred):
    if true != p:
        print(f"Ticket: '{ticket}' | True: {true} | Predicted: {p}")

print("\n=== FINAL COMPARISON ===")
print(f"ML Model Accuracy: {acc:.2f}")
print(f"Keyword Rule Accuracy: {rule_acc:.2f}")
print("Recommendation: Use ML Model - it learns patterns, keyword rule fails on new words.")