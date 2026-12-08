"""Turn pytest's JUnit XML results into a readable table on the GitHub run page.

Usage: python scripts/test_summary.py reports/junit.xml "UI tests"
GitHub shows anything written to the file named in $GITHUB_STEP_SUMMARY
on the run's Summary page. Run locally, it just prints the table.
"""
import os
import sys
import xml.etree.ElementTree as ET


def main(xml_file: str, title: str) -> None:
    root = ET.parse(xml_file).getroot()
    rows, counts = [], {"✅ Passed": 0, "❌ Failed": 0, "⚠️ Error": 0, "⏭️ Skipped": 0}

    for case in root.iter("testcase"):
        name = f"{case.get('classname', '')}::{case.get('name', '')}"
        message = ""
        if case.find("failure") is not None:
            status, message = "❌ Failed", case.find("failure").get("message", "")
        elif case.find("error") is not None:
            status, message = "⚠️ Error", case.find("error").get("message", "")
        elif case.find("skipped") is not None:
            status, message = "⏭️ Skipped", case.find("skipped").get("message", "")
        else:
            status = "✅ Passed"
        counts[status] += 1
        short = message.splitlines()[0][:150].replace("|", "\\|") if message else ""
        rows.append((status, name, f"{float(case.get('time', 0)):.1f}s", short))

    # Failures first, so they are the first thing you see
    rows.sort(key=lambda r: r[0] == "✅ Passed")

    lines = [f"## {title}", "", " · ".join(f"{k}: **{v}**" for k, v in counts.items()), ""]
    lines += ["| Result | Test | Time | Error |", "|---|---|---|---|"]
    lines += [f"| {s} | `{n}` | {t} | {m} |" for s, n, t, m in rows]
    text = "\n".join(lines) + "\n"

    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "Test results")
