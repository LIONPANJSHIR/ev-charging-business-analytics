def check_uniqueness(df, columns):
    duplicates = df.duplicated(subset=columns).sum()

    return {
        "total_rows": len(df),
        "unique_rows": len(df) - duplicates,
        "duplicates": duplicates,
        "uniqueness_pct": (
            round((1 - duplicates / len(df)) * 100, 4) if len(df) else None
        ),
        "status": ("EMPTY" if df.empty else "PASS" if duplicates == 0 else "FAIL"),
    }
