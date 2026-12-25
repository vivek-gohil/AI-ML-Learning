import pandas as pd

# Create test scores.
# Two students have the same score.
scores = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Score": [88, 75, 88, 92, 75]
})

print("Scores:")
print(scores)

# --------------------------------------------------
# 1. Default rank
# --------------------------------------------------

# rank() gives 1 to the lowest value by default.
# Equal values share the average of their positions.

scores["AverageRank"] = scores["Score"].rank()

print("\nAverage Rank for Tied Scores:")
print(scores)

# --------------------------------------------------
# 2. Rank from high to low
# --------------------------------------------------

# ascending=False gives rank 1 to the highest score.

scores["HighScoreRank"] = scores["Score"].rank(ascending=False)

print("\nRank From High Score to Low Score:")
print(scores[["Name", "Score", "HighScoreRank"]])

# --------------------------------------------------
# 3. Other ways to handle tied values
# --------------------------------------------------

# method="min" gives every tied value the best shared rank.
# method="dense" does the same, but the next rank does not skip numbers.

scores["MinRank"] = scores["Score"].rank(method="min", ascending=False)
scores["DenseRank"] = scores["Score"].rank(method="dense", ascending=False)

print("\nMin Rank and Dense Rank:")
print(scores[["Name", "Score", "MinRank", "DenseRank"]])

# --------------------------------------------------
# 4. Rank as a percentage
# --------------------------------------------------

scores["PercentRank"] = scores["Score"].rank(pct=True)

print("\nPercent Rank:")
print(scores[["Name", "Score", "PercentRank"]])
