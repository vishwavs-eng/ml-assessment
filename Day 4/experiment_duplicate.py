# Experiment - Duplicate Detection using rapidfuzz
from rapidfuzz import fuzz
from itertools import combinations

# 20 customer records - idhula 6 per near-duplicate groups
records = [
    "Arun Kumar",        # 0
    "Arun Kumar.",       # 1 - duplicate of 0
    "Arun K",            # 2 - duplicate of 0,1
    "Priya Sharma",      # 3
    "Priya Sharmma",     # 4 - duplicate of 3 (typo)
    "Priya S",           # 5 - duplicate of 3,4
    "Arjun Kumar",       # 6 - vera customer, aana peru similar (FP aagalam)
    "Priya Sharmila",    # 7 - vera customer, aana peru similar (FP aagalam)
    "Rahul Verma",       # 8
    "Sneha Patel",       # 9
    "Vikram Singh",      # 10
    "Kavya Reddy",       # 11
    "Manoj Tiwari",      # 12
    "Divya Nair",        # 13
    "Ananya Iyer",       # 14
    "Rohit Gupta",       # 15
    "Meera Joshi",       # 16
    "Karthik Raja",      # 17
    "Lakshmi Devi",      # 18
    "Pooja Hegde",       # 19
]

# Unmaiyana duplicates - namakku theriyum (Ground Truth)
true_duplicates = {(0,1), (0,2), (1,2), (3,4), (3,5), (4,5)}

def evaluate(threshold):
    predicted = set()
    print(f"\n--- Threshold {threshold} ---")
    for i, j in combinations(range(len(records)), 2):
        score = fuzz.partial_ratio(records[i], records[j])
        if score >= threshold:
            predicted.add((i,j))
            print(f"{score:.0f}% : '{records[i]}' <-> '{records[j]}'")

    tp = len(predicted & true_duplicates)
    fp = len(predicted - true_duplicates)
    fn = len(true_duplicates - predicted)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0

    print(f"TP={tp}, FP={fp}, FN={fn}")
    print(f"Precision: {precision:.2f}, Recall: {recall:.2f}")
    return precision, recall

for t in [80, 85, 90]:
    evaluate(t)

print("\nConclusion: Threshold 85 is best - Balance of Precision and Recall!")