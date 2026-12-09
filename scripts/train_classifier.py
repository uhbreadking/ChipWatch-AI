import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_recall_fscore_support
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.pipeline import make_pipeline

from src.classify_rules import classify_headline

LABELS_FILE = "data/labels/to_label.csv"
DISRUPTION_LABELS = ["Manufacturing", "Geopolitical", "Logistics", "Financial"]
SEED = 42


def build_model():
    return make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english"), #turns each headline into word scores
        LogisticRegression(class_weight="balanced", max_iter=1000), #learns a weight for every word and phrase: positive weights push toward "disruption," negative ones toward "not."
    )


def report(name, truth, predicted):
    precision, recall, f1, _ = precision_recall_fscore_support(
        truth, predicted, average="binary", zero_division=0
    )
    tn, fp, fn, tp = confusion_matrix(truth, predicted, labels=[False, True]).ravel()
    print(f"  {name:<22} Precision {precision:.2f}   Recall {recall:.2f}   F1 {f1:.2f}   "
          f"(TP {tp}, FP {fp}, FN {fn}, TN {tn})")


def main():
    df = pd.read_csv(LABELS_FILE, encoding="utf-8-sig", keep_default_na=False)
    df = df[df["label"] != "Unclear"].reset_index(drop=True)

    y = df["label"].isin(DISRUPTION_LABELS).to_numpy()
    groups = np.where(df["event_group_id"] != "", df["event_group_id"], df["headline_id"])

    splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
    df["model_flagged"] = cross_val_predict(build_model(), df["title"], y, groups=groups, cv=splitter)
    df["rules_flagged"] = [classify_headline(t)[0] != "No signal" for t in df["title"]]
    df["is_disruption"] = y

    print("=== Classifier vs. keyword rules (5-fold group cross-validation) ===\n")
    for sample_name, rows in [("All headlines", df),
                              ("Ordinary sample", df[df["sample_source"] == "ordinary"]),
                              ("Enriched sample", df[df["sample_source"] == "enriched"])]:
        print(f"{sample_name} ({len(rows)} headlines, {int(rows['is_disruption'].sum())} disruptions)")
        report("Keyword rules", rows["is_disruption"], rows["rules_flagged"])
        report("Classifier", rows["is_disruption"], rows["model_flagged"])
        print()

    columns = ["headline_id", "label", "event_status", "title"]
    missed = df[df["is_disruption"] & ~df["model_flagged"]]
    print(f"=== Classifier missed: {len(missed)} ===")
    print(missed[columns].to_string(index=False, max_colwidth=85))
    wrong = df[~df["is_disruption"] & df["model_flagged"]]
    print(f"\n=== Classifier false alarms: {len(wrong)} ===")
    print(wrong[columns].to_string(index=False, max_colwidth=85))

    model = build_model().fit(df["title"], y)
    words = model[0].get_feature_names_out()
    weights = model[1].coef_[0]
    order = np.argsort(weights)
    print("\n=== Words pushing toward 'disruption' ===")
    print(", ".join(words[order[-15:][::-1]]))
    print("\n=== Words pushing toward 'not a disruption' ===")
    print(", ".join(words[order[:15]]))


if __name__ == "__main__":
    main()