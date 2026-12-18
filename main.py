"""Print a three-word production outage alert with a parenthetical reason.

Entry for make.fun's "The Funniest Three-Word Production Outage Alert".
The program writes one line (at most 140 characters) to /output/entry.txt:
exactly three words of alert, then a brief parenthetical reason.

The joke: every roadmap slips, every release is late -- except the outage,
which somehow shipped ahead of schedule. Downtime is the one deliverable
this team has ever delivered early.
"""

import os
import sys

ALERT = "Downtime Shipped Early (finally, a release ahead of schedule)"
MAX_CHARS = 140
ALERT_WORDS = 3


def validate_alert(line):
    """Check the competition form; return a list of problems (empty = ok)."""
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("alert must be a single line")
    if not line.strip():
        problems.append("alert must not be blank")
    if len(line) > MAX_CHARS:
        problems.append(f"alert is {len(line)} characters, over {MAX_CHARS}")
    head, sep, tail = line.partition("(")
    if not sep or not tail.rstrip().endswith(")"):
        problems.append("alert needs a parenthetical reason at the end")
    words = head.split()
    if len(words) != ALERT_WORDS:
        problems.append(
            f"alert has {len(words)} words before the parenthesis, "
            f"needs exactly {ALERT_WORDS}"
        )
    reason = tail.rstrip().removesuffix(")").strip()
    if sep and not reason:
        problems.append("parenthetical reason must not be empty")
    return problems


def output_path():
    """Return where the entry text belongs in this environment."""
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(line, path):
    """Write the line plus a trailing newline, replacing any old entry."""
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.replace(tmp_path, path)


def main():
    problems = validate_alert(ALERT)
    if problems:
        for problem in problems:
            print(f"invalid alert: {problem}", file=sys.stderr)
        return 1
    write_entry(ALERT, output_path())
    print(ALERT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
