import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

LABELS_FILE = "data/labels/to_label.csv"
THRESHOLD = 0.35


def main():
    df = pd.read_csv(LABELS_FILE, encoding="utf-8-sig", keep_default_na=False)

    vectors = TfidfVectorizer(stop_words="english").fit_transform(df["title"])
    similarity = cosine_similarity(vectors)

    parent = list(range(len(df)))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i in range(len(df)):
        for j in range(i + 1, len(df)):
            if similarity[i, j] >= THRESHOLD:
                parent[find(j)] = find(i)

    clusters = {}
    for i in range(len(df)):
        clusters.setdefault(find(i), []).append(i)

    suggestions = [rows for rows in clusters.values() if len(rows) > 1]
    print(f"Suggested groups: {len(suggestions)}\n")

    for number, rows in enumerate(suggestions, start=1):
        print(f"--- Suggestion {number} ---")
        for i in rows:
            row = df.iloc[i]
            group = row["event_group_id"] or "-"
            print(f"  {row['headline_id']}  [{group:<7}] {row['label']:<17} {row['published_at']:<11} {row['title'][:80]}")
        print()


if __name__ == "__main__":
    main()