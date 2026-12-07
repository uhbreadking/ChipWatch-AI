import shutil

import pandas as pd

LABELS_FILE = "data/labels/to_label.csv"
BACKUP_FILE = "data/labels/to_label_before_groups.csv"

GROUPS = {
    "EVT001": ["H005", "H021", "H045", "H054", "H072", "H116", "H158", "H185"],
    "EVT002": ["H008", "H009", "H059", "H100", "H122", "H151"],
    "EVT003": ["H142", "H177"],
    "EVT004": ["H026", "H166", "H183", "H192"],
    "EVT005": ["H127", "H143"],
    "EVT006": ["H012", "H141"],
    "EVT007": ["H109", "H136"],
    "EVT008": ["H123", "H134", "H176"],
    "EVT009": ["H001", "H024"],
    "EVT010": ["H174", "H194"],
    "EVT011": ["H033", "H108"],
    "EVT012": ["H032", "H047", "H094", "H159"],
    "EVT013": ["H053", "H069", "H101", "H182"],
    "EVT014": ["H081", "H147", "H155"],
    "EVT015": ["H087", "H131"],
    "EVT016": ["H096", "H169"],
}

LABEL_FIXES = {
    "H100": ("Geopolitical", "Potential"),
    "H101": ("Not a disruption", "None"),
    "H012": ("Logistics", "Potential"),
    "H136": ("Manufacturing", "Active"),
    "H026": ("Manufacturing", "Announced"),
}


def main():
    df = pd.read_csv(LABELS_FILE, encoding="utf-8-sig", keep_default_na=False)
    known_ids = set(df["headline_id"])

    all_listed = [hid for ids in GROUPS.values() for hid in ids]
    repeated = {hid for hid in all_listed if all_listed.count(hid) > 1}
    unknown = (set(all_listed) | set(LABEL_FIXES)) - known_ids
    if repeated or unknown:
        raise SystemExit(f"Stopped. Repeated IDs: {sorted(repeated)}. Unknown IDs: {sorted(unknown)}")

    shutil.copy(LABELS_FILE, BACKUP_FILE)

    df["event_group_id"] = ""
    for group_id, ids in GROUPS.items():
        df.loc[df["headline_id"].isin(ids), "event_group_id"] = group_id

    for hid, (label, status) in LABEL_FIXES.items():
        row = df["headline_id"] == hid
        old = f"{df.loc[row, 'label'].iloc[0]} / {df.loc[row, 'event_status'].iloc[0]}"
        df.loc[row, "label"] = label
        df.loc[row, "event_status"] = status
        print(f"{hid}: {old}  ->  {label} / {status}")

    df.to_csv(LABELS_FILE, index=False, encoding="utf-8-sig")
    print(f"\nBackup saved to {BACKUP_FILE}")
    print(f"Applied {len(GROUPS)} groups covering {len(all_listed)} headlines.")


if __name__ == "__main__":
    main()