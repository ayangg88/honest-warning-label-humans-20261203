"""Write the selected human warning label to the bounty output file."""

from pathlib import Path


ENTRY = 'CAUTION: May dismiss every compliment while preserving one insult in museum conditions.'


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
