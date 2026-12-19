"""Build the US personal saving rate and its parts, monthly since 1959, from the US Bureau of Economic Analysis (BEA),
National Income and Product Accounts table 2.6 (Personal Income and Its Disposition, Monthly).

Reads BEA's flat file of every monthly NIPA series (NipaDataM.txt, about 37 MB, long format SeriesCode,Period,Value
with periods like 1959M01 and thousands separators) and keeps the series below.
Writes data/us-personal-saving-rate.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://apps.bea.gov/national/Release/TXT/NipaDataM.txt"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
SERIES = [  # (output column, BEA series code)
    ("saving_rate", "A072RC"), ("personal_saving", "A071RC"), ("personal_income", "A065RC"),
    ("disposable_income", "A067RC"), ("personal_outlays", "A068RC"), ("consumption", "DPCERC"),
    ("real_disposable_income_per_person", "A229RX"),
]


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    text = urllib.request.urlopen(req, timeout=300).read().decode("utf-8-sig")
    codes = {code: col for col, code in SERIES}
    data = {}
    reader = csv.reader(io.StringIO(text))
    assert next(reader)[0].lstrip("%") == "SeriesCode"
    for code, period, value in reader:
        if code in codes:
            month = f"{period[:4]}-{period[5:]}"
            assert period[4] == "M" and len(period) == 7, period
            data.setdefault(month, {})[codes[code]] = value.replace(",", "")
    months = sorted(data)
    assert months[0] == "1959-01", months[0]
    complete = [m for m in months if len(data[m]) == len(SERIES)]
    assert complete == months, set(months) - set(complete)
    with open(ROOT / "data" / "us-personal-saving-rate.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", *(col for col, _ in SERIES)])
        for m in months:
            w.writerow([m, *(data[m][col] for col, _ in SERIES)])
    print(f"{months[0]}..{months[-1]} ({len(months)} months)")


if __name__ == "__main__":
    main()
