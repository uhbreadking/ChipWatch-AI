import pandas as pd
from sklearn.metrics import confusion_matrix, precision_recall_fscore_support

from src.classify_rules import classify_headline

LABELS_FILE = "data/labels/to_label.csv"
DISRUPTION_LABELS = ["Manufacturing", "Geopolitical", "Logistics", "Financial"]


def binary_metrics(truth, predicted):
    precision, recall, f1, _ = precision_recall_fscore_support(
        truth, predicted, average="binary", zero_division=0
    )
    tn, fp, fn, tp = confusion_matrix(truth, predicted, labels=[False, True]).ravel()
    return precision, recall, f1, tp, fp, fn, tn


def print_metrics(name, data):
    precision, recall, f1, tp, fp, fn, tn = binary_metrics(data["is_disruption"], data["rule_flagged"])
    print(f"{name} ({len(data)} headlines, {int(data['is_disruption'].sum())} disruptions)")
    print(f"  Precision: {precision:.2f}   Recall: {recall:.2f}   F1: {f1:.2f}")
    print(f"  Flagged correctly (TP): {tp}   Wrongly flagged (FP): {fp}   "
          f"Missed (FN): {fn}   Correctly ignored (TN): {tn}\n")


def main():
    df = pd.read_csv(LABELS_FILE, encoding="utf-8-sig", keep_default_na=False)
    df = df[df["label"] != "Unclear"].copy()

    results = df["title"].apply(classify_headline)
    df["rule_label"] = [label for label, _ in results]
    df["rule_terms"] = [", ".join(terms) for _, terms in results]

    df["is_disruption"] = df["label"].isin(DISRUPTION_LABELS)
    df["rule_flagged"] = df["rule_label"] != "No signal"

    print("=== Keyword rules vs. hand labels (disruption vs. not) ===\n")
    print_metrics("All headlines", df)
    print_metrics("Ordinary sample", df[df["sample_source"] == "ordinary"])
    print_metrics("Enriched sample", df[df["sample_source"] == "enriched"])

    print("=== Category accuracy on correctly flagged headlines ===\n")
    caught = df[df["is_disruption"] & df["rule_flagged"]]
    same_category = (caught["rule_label"] == caught["label"]).sum()
    print(f"  Rules chose the same category as the hand label: {same_category} of {len(caught)}\n")

    columns = ["headline_id", "label", "event_status", "rule_label", "rule_terms", "title"]
    missed = df[df["is_disruption"] & ~df["rule_flagged"]]
    print(f"=== Missed disruptions (false negatives): {len(missed)} ===")
    print(missed[columns].to_string(index=False, max_colwidth=80))

    wrong = df[~df["is_disruption"] & df["rule_flagged"]]
    print(f"\n=== Wrongly flagged (false positives): {len(wrong)} ===")
    print(wrong[columns].to_string(index=False, max_colwidth=80))


if __name__ == "__main__":
    main()