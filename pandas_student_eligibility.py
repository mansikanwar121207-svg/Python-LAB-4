import sys
import pandas as pd


def process_students(records: list[tuple[str, float, float]]) -> None:
    if not records:
        print("No Eligible Students")
        return

    df = pd.DataFrame(records, columns=["name", "marks", "attendance"])

    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
        return

    eligible = eligible.sort_values(
        by=["marks", "name"],
        ascending=[False, True],
        kind="mergesort",
    ).reset_index(drop=True)

    for _, row in eligible.iterrows():
        marks_str = f"{row['marks']:g}"
        att_str = f"{row['attendance']:g}"
        print(f"{row['name']} {marks_str} {att_str}")

    print(f"Total Eligible Students: {len(eligible)}")


def main() -> None:
    lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
    if not lines:
        print("No Eligible Students")
        return

    n = int(lines[0])
    records: list[tuple[str, float, float]] = []

    for line in lines[1 : 1 + n]:
        parts = line.split()
        if len(parts) < 3:
            continue
        name = parts[0]
        marks = float(parts[1])
        attendance = float(parts[2])
        records.append((name, marks, attendance))

    process_students(records)


if __name__ == "__main__":
    main()
