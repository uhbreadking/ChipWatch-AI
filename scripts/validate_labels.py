import re

import pandas as pd

LABELS_FILE = "data/labels/to_label.csv"

LABELS = {"Manufacturing", "Geopolitical", "Logistics", "Financial", "Not a disruption", "Unclear"}
STATUSES = {"Active", "Announced", "Potential", "Recovery", "Resolved", "None", "Unclear"}
DISRUPTION_LABELS = {"Manufacturing", "Geopolitical", "Logistics", "Financial"}


def main():
    df = pd.read_csv(LABELS_FILE, encoding="utf-8-sig", keep_default_na=False)
    problems = []

    for _, row in df.iterrows():
        hid, label, status = row["headline_id"], row["label"].strip(), row["event_status"].strip()

        if label == "":
            problems.append(f"{hid}: label is blank")
        elif label not in LABELS:
            problems.append(f"{hid}: unknown label '{label}'")

        if status == "":
            problems.append(f"{hid}: event_status is blank")
        elif status not in STATUSES:
            problems.append(f"{hid}: unknown status '{status}'")

        if label == "Not a disruption" and status not in ("None", ""):
            problems.append(f"{hid}: 'Not a disruption' should have status None, not '{status}'")
        if label in DISRUPTION_LABELS and status in ("None", "Unclear"):
            problems.append(f"{hid}: {label} should not have status '{status}'")
        if label == "Unclear" and status not in ("Unclear", ""):
            problems.append(f"{hid}: 'Unclear' should have status Unclear, not '{status}'")

        if re.search(r"\w\?\w|\s\?\s", row["title"]):
            problems.append(f"{hid}: title may have lost characters ('?'): {row['title'][:70]}")

    print(f"Headlines: {len(df)}\n")
    print("Labels:")
    print(df["label"].value_counts().to_string())
    print("\nStatuses:")
    print(df["event_status"].value_counts().to_string())
    print("\nLabels by sample:")
    print(pd.crosstab(df["label"], df["sample_source"]).to_string())

    groups = df[df["event_group_id"].str.strip() != ""]["event_group_id"].value_counts()
    print(f"\nEvent groups: {len(groups)} groups covering {groups.sum()} headlines")
    singles = groups[groups == 1]
    if len(singles) > 0:
        print(f"Groups with only one headline (check these): {', '.join(singles.index)}")

    print(f"\nProblems found: {len(problems)}")
    for problem in problems:
        print("  " + problem)


if __name__ == "__main__":
    main()