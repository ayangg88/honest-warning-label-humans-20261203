"""Place the chosen human warning on its own line in the output directory."""

from pathlib import Path


def publish_label():
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        "CAUTION: May dismiss every compliment while preserving one insult in museum conditions.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    publish_label()
