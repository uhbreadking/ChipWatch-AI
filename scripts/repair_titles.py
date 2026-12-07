import re
import shutil

import pandas as pd

LABELS_FILE = "data/labels/to_label.csv"
BACKUP_FILE = "data/labels/to_label_backup.csv"


def repair(text):
    text = re.sub(r"(\w)\?(s|t|re|ve|ll|d|m)\b", r"\1'\2", text)  # Intel?s -> Intel's, Isn?t -> Isn't
    text = re.sub(r"\s\?\s", " - ", text)                          # "Drop ? Production" -> "Drop - Production"
    return text


def main():
    shutil.copy(LABELS_FILE, BACKUP_FILE)
    df = pd.read_csv(LABELS_FILE, encoding="utf-8-sig", keep_default_na=False)

    before = df["title"].copy()
    df["title"] = df["title"].apply(repair)
    changed = (before != df["title"]).sum()

    df.to_csv(LABELS_FILE, index=False, encoding="utf-8-sig")
    print(f"Backup saved to {BACKUP_FILE}")
    print(f"Repaired {changed} titles.\n")

    leftover = df[df["title"].str.contains(r"\w\?\w|\?\w", regex=True)]
    print(f"Titles still containing a suspicious '?': {len(leftover)}")
    for _, row in leftover.iterrows():
        print(f"  {row['headline_id']}: {row['title'][:90]}")

    bad_sources = df[df["source"].str.contains(r"\?", regex=True)]
    print(f"\nPublishers containing '?': {len(bad_sources)}")
    for _, row in bad_sources.iterrows():
        print(f"  {row['headline_id']}: {row['source']}")


if __name__ == "__main__":
    main()