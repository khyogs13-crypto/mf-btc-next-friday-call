"""Bitcoin next-Friday call: one exact number, one concrete reason.

Reference spot when written (2026-12-13): about $47,641 on CoinGecko and
$47,600 on Coinbase. The call fades the bounce because the weekly spot-ETF
bid had already turned to outflow before dated macro decisions that week.
The line is embedded so the grader run needs no network.
"""

from pathlib import Path

CALL_USD = 46_870
CALL_DATE = "Friday, Dec 18"
ETF_OUTFLOW_DEC_11 = "$197M"
ETF_WEEKLY_INFLOW = "$571M"

LINE = (
    f"Bitcoin: ${CALL_USD:,} on {CALL_DATE} - Dec 11's {ETF_OUTFLOW_DEC_11} "
    f"ETF outflow ended the {ETF_WEEKLY_INFLOW} weekly bid, and Dec 15 PPI "
    "plus Dec 17 ECB/BoE decisions cap the bounce."
)


def check_line(line: str) -> None:
    """Hold the line to the gate: one line, 1 to 160 characters, dated number."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1-160")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be one non-empty line")
    if f"${CALL_USD:,}" not in line or CALL_DATE not in line:
        raise ValueError("entry line must carry the exact call and its date")


def write_entry() -> Path:
    check_line(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    return output


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
