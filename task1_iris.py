# Task 1 - Classification and Clustering (Iris Dataset)

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
import pandas as pd

# 1. Load data
iris = load_iris()
X = iris.data
y = iris.target
print("Features:", iris.feature_names)
print("Target:", iris.target_names)

# 2. Split 80/20
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"\nTrain: {len(X_train)}, Test: {len(X_test)}")

# 3. Supervised - Logistic Regression
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='macro')
cm = confusion_matrix(y_test, y_pred)

print("\n--- Logistic Regression (Supervised) ---")
print(f"Accuracy: {acc:.2f} | F1 (macro): {f1:.2f}")
print("Confusion Matrix:")
print(cm)

# 4. Unsupervised - KMeans
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X)

print("\n--- KMeans (Unsupervised) ---")
print("Cluster sizes:", pd.Series(clusters).value_counts().sort_index().tolist())

# 5. Compare clusters vs real species
print("\nComparison (Cluster vs Real Species):")
print(pd.crosstab(pd.Series(clusters, name='Cluster'),
                  pd.Series(y, name='Species')))

# 6. Observations - 3 lines
print("""
Observations:
1. Logistic Regression almost perfect ah predict pannudhu - confusion matrix la
   values ellam diagonal la iruku, adhu model correct ah classify pannudhu nu kaatuthu.
2. KMeans labels paakama clusters create pannalum, oru cluster (Cluster 0) setosa
   species ah full ah thaniya pirichiduchu, aana versicolor & virginica konjam mix aayiduchu
   because avanga features overlap aaguthu.
3. Supervised model ku accuracy 0.97 kedaikuthu, unsupervised ku direct accuracy illa -
   adhukku cluster ah real label oda compare panni thaan purinjikanum.
""")

print("""
Which needs labelled data?
Logistic Regression ku labelled data venum, because adhu input + correct output (species)
paathu thaan learn pannum. KMeans ku labels theva illa, adhu data oda pattern / distance
paathu thanaave group pannidum.
""")