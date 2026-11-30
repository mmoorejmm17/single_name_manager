"""Escape currency dollar signs in markdown reports so no viewer (VS Code, Markdown Preview Enhanced, GitHub) treats '$...$' as a math formula.

    python credit_reports/escape_dollars.py credit_reports/OI.md [more.md ...]

'$40mm' becomes '\\$40mm' (a backslash before the dollar sign). Inline code spans (between backticks) are left alone, and already-escaped dollar signs are not doubled, so it is safe to re-run.
Run it on every new report. Real formulas would need their dollar signs left unescaped, which this tool does not do.
"""
import re
import sys
from pathlib import Path

BS = chr(92)
DOLLAR = re.compile('(?<!' + re.escape(BS) + ')' + re.escape('$'))


def escape(text):
    parts = re.split(r'(`[^`\n]*`)', text)            # odd indexes are code spans: leave them alone
    n = 0
    for i in range(0, len(parts), 2):
        parts[i], k = DOLLAR.subn(BS + '$', parts[i])
        n += k
    return ''.join(parts), n


if __name__ == '__main__':
    for name in sys.argv[1:]:
        p = Path(name)
        new, n = escape(p.read_text(encoding='utf-8'))
        p.write_text(new, encoding='utf-8', newline='')
        print(f'{name}: escaped {n} dollar sign(s)')
