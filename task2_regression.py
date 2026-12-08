# Task 2 - Regression Metrics (Diabetes Dataset)

from sklearn.datasets import load_diabetes, load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, roc_auc_score, roc_curve
import numpy as np
import matplotlib.pyplot as plt

# 1. Load Diabetes dataset
X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Train: {len(X_train)}, Test: {len(X_test)}")

# 2. Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\n--- Linear Regression ---")
print(f"MAE: {mae:.2f} | RMSE: {rmse:.2f} | R2: {r2:.2f}")

# 3. Baseline - Always predict mean
mean_val = y_train.mean()
y_base = np.full_like(y_test, mean_val, dtype=float)

mae_base = mean_absolute_error(y_test, y_base)
rmse_base = np.sqrt(mean_squared_error(y_test, y_base))
r2_base = r2_score(y_test, y_base)

print("\n--- Baseline (Mean Predictor) ---")
print(f"MAE: {mae_base:.2f} | RMSE: {rmse_base:.2f} | R2: {r2_base:.2f}")

# 4. Metrics Table
print("\n=== Metrics Table ===")
print(f"{'Model':<20} | {'MAE':<8} | {'RMSE':<8} | {'R2':<8}")
print("-" * 50)
print(f"{'Baseline (Mean)':<20} | {mae_base:<8.2f} | {rmse_base:<8.2f} | {r2_base:<8.2f}")
print(f"{'LinearRegression':<20} | {mae:<8.2f} | {rmse:<8.2f} | {r2:<8.2f}")

print("""
Comparison - 3 lines:
1. Linear Regression Baseline vida MAE & RMSE la kammi ah iruku, R2 um 0 la irundhu
   ~0.45 ku yeriduchu, adhu model mean ah vida nalla predict pannudhu nu kaatuthu.
2. Aana R2 0.45 thaan, adhu 45% variance mattum thaan explain pannudhu, innum
   55% miss aaguthu, so model useful aana perfect illa.
3. Baseline ah vida better ah irukradhaala model really useful thaan, aana
   production ku munnadi innum features / better model try pannanum.
""")

print("""
Which metric for non-technical client?
MAE ah kaamipen, because adhu "average ah evlo thappu pannrom" nu simple
rupees / units la sollum. RMSE & R2 technical ah puriya kashtam.
""")

# 5. BONUS - AUC + ROC Curve (Setosa vs Others)
print("\n--- BONUS: AUC (Setosa vs Others) ---")
iris = load_iris()
X_iris = iris.data
y_binary = (iris.target == 0).astype(int)  # 1 = Setosa, 0 = Others

Xtr, Xte, ytr, yte = train_test_split(X_iris, y_binary, test_size=0.2, random_state=42, stratify=y_binary)
clf = LogisticRegression(max_iter=200)
clf.fit(Xtr, ytr)
y_proba = clf.predict_proba(Xte)[:, 1]

auc = roc_auc_score(yte, y_proba)
print(f"AUC: {auc:.2f} - 1.00 na perfect separation!")

fpr, tpr, _ = roc_curve(yte, y_proba)
plt.figure()
plt.plot(fpr, tpr, label=f"ROC (AUC = {auc:.2f})")
plt.plot([0, 1], [0, 1], linestyle='--', label="Random")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve - Setosa vs Others")
plt.legend()
plt.savefig("roc_curve.png")
print("ROC Curve saved as roc_curve.png")
plt.show()