# Proposal 5 - Detect Duplicate Customer Records

## 1. Problem
The CRM has 50,000 customer records, but many are duplicates. The same customer is created 2-3 times as "Rajesh Kumar", "Rajesh K", and "R. Kumar" with the same phone number. The sales team is confused about whom to call, marketing sends 2 emails to the same person, and reports show 50,000 customers while the actual number is only 38,000. Manual cleaning will take 1 month.

## 2. Recommended Approach
**Layered Approach - Exact SQL Matching + Fuzzy String Matching + Embeddings.**

We will not use only one method. We will use 3 layers:

**Layer 1 - Exact SQL Matching (Fastest, 100% Sure):**
Query: WHERE phone = phone OR email = email
If phone or email matches exactly, it is a sure duplicate. No ML needed. This catches 60% of duplicates in milliseconds.

**Layer 2 - Fuzzy String Matching (For name/address differences):**
"Rajesh Kumar" vs "Rajesh K" is not exact, but similar. Fuzzy logic gives a similarity score. If score is above 85% and phone matches, we flag it as a duplicate. This handles spelling mistakes and short forms.

**Layer 3 - Embeddings (For meaning-level matching):**
"Rajesh Kumar, Chennai" vs "Mr R Kumar, Madras" - words are different, meaning is same. Embeddings convert text to numbers and check similarity. This is advanced, slow, and costly, so we use it only for suspicious records that Layers 1 and 2 could not decide.

**Flow Diagram:**
CRM Records (50,000)
        |
        v
[Layer 1: Exact SQL Matching]
Phone / Email exact match?
   | YES -> 100% Duplicate -> Auto Merge Queue
   | NO
        v
[Layer 2: Fuzzy String Matching]
Name / Address similarity > 85% ?
   | YES -> Possible Duplicate -> Human Review Queue
   | NO
        v
[Layer 3: Embeddings Matching]
Meaning same? Similarity > 90% ?
   | YES -> Possible Duplicate -> Human Review Queue
   | NO -> Not Duplicate -> Keep Separate
        |
        v
Human Confirms -> Merge / Reject -> Final Clean CRM

Why layered? Only SQL will miss "Rajesh K". Only Embeddings will be slow, costly, and risky. Layered is fast, cheap, and accurate.

## 3. Data Requirements
- Customer Fields: Full Name, Phone Number, Email ID, Address, City, Pincode
- Labelled Sample of True Duplicates: 500 pairs confirmed by the data team as "same customer"
- Non-Duplicate Sample: 500 pairs confirmed as "different customers"
- Merge Rule: When duplicate is found, which record to keep? Latest or oldest? Client must confirm.
- Privacy: Phone and email are sensitive. Store masked, access only for data team.

## 4. Evaluation Metric
**Precision and Recall - Both are important, but PRECISION matters more.**

- Precision (Target: 0.95+): Out of 100 records flagged as duplicate, 95 must be truly duplicate.
- Recall (Target: 0.90+): Out of all true duplicates, we must find at least 90%.

Which matters more? PRECISION.
Reason: Merging wrong records is very costly. If we merge Rajesh and Ramesh by mistake, Ramesh's order history will be deleted. That is a big loss and customer complaint. Missing a few duplicates is okay, we can catch them in the next run. Wrong merge cannot be undone easily. So Precision > Recall.

## 5. Estimated Build Time - 9 Days
- Day 1-2: Data cleaning - Fix phone format (+91, spaces), email to lowercase
- Day 3-4: Build Layer 1 SQL Matching
- Day 5-6: Build Layer 2 Fuzzy Matching and Layer 3 Embeddings
- Day 7: Build Human Review Queue UI - Side-by-side records, Merge / Not Duplicate button
- Day 8: Test on 1,000 records, check Precision and Recall
- Day 9: Auto-merge script, backup, and handover

What Client Must Provide: CRM export, 500 true duplicate pairs, 500 non-duplicate pairs, merge rule.

## 6. Key Trade-offs

**Main Trade-off: Automatic Merge vs Human Review Queue**

Automatic Merge: Very fast, cleans 50,000 records in 1 day. But risky. One wrong merge means data loss.

Human Review Queue: Slow, data team must review 100 records daily. But safe. No wrong merge.

Our Solution - Hybrid:
- 99-100% confidence (Exact phone + email match) = Auto Merge
- 85-99% confidence = Human Review Queue, human must confirm
- Below 85% = Not Duplicate

This gives both speed and safety.

Where Human Should Be Involved:
- Data team reviews the Human Review Queue daily
- Automatic backup before every merge
- Weekly audit report of what was merged and what was rejected

## 7. Experiment Results - Real Numbers

I ran a quick experiment with 20 records and 6 true duplicate pairs using rapidfuzz (partial_ratio).

- Threshold 80: Precision 0.55, Recall 1.00 - All duplicates found, but 5 wrong records also flagged (e.g., Arjun Kumar vs Arun Kumar). High risk of wrong merge.
- Threshold 85: Precision 0.55, Recall 1.00 - Same as 80, false positives did not reduce.
- Threshold 90: Precision 0.60, Recall 1.00 - Slightly better, but still false positives due to similar names.

Best Threshold: 90 for auto-flagging, 85-90 for human review.
Justification: Precision is critical. Even at 90, similar names cause false positives, so we cannot auto-merge on name alone. We must combine name with phone/email (Layer 1 + Layer 2). For 85-95% similarity, send to human. Only auto-merge when phone + email both match exactly.

Learning from experiment: Name-only matching is not enough. Layered approach with SQL + Fuzzy + Embeddings is required.