"""Nineish entry writer.

Writes the App Store description for Nineish, an app that generates
one funny, ready-to-send excuse for being late to work. The copy is
kept as a single constant so the exact judged text is easy to audit
against the 500-character gate before every run.
"""

from pathlib import Path

# App Store description: benefit first, concrete controls, one example
# excuse, scannable features, and a closing invitation to download.
ENTRY_TEXT = """Nineish turns running late into one funny, ready-to-send excuse.
Pick 5, 15, or 45 minutes late, choose boss, client, or team chat, then tap once to copy a line like: "Sorry—my neighbor's parrot learned my alarm and now negotiates snooze in my voice."
• Believable, professional, or gloriously absurd tones
• Lock-screen widget, favorites, and no repeats to the same boss
Download Nineish and walk in with your story already handled."""


def write_entry(output_path: Path = Path("/output/entry.txt")) -> Path:
    """Write the entry text, creating the output directory if needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    return output_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
