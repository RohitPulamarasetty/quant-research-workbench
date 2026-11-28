"""Refresh the README with GitHub's repository-wide 14-day unique visitor count."""
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess

REPO = "RohitPulamarasetty/quant-research-workbench"
README = Path(__file__).resolve().parents[1] / "README.md"


def snapshot(document: str, uniques: int, day: str) -> str:
    """Replace one marked block with a dated aggregate count."""
    if type(uniques) is not int or uniques < 0:
        raise ValueError("GitHub must supply a nonnegative unique visitor count")
    pattern = r"<!-- traffic:start -->.*?<!-- traffic:end -->"
    if len(re.findall(pattern, document, flags=re.DOTALL)) != 1:
        raise ValueError("Expected exactly one traffic block")
    message = f"**Unique repository visitors, last 14 days:** {uniques:,} (retrieved {day} UTC)."
    return re.sub(pattern, f"<!-- traffic:start -->\n{message}\n<!-- traffic:end -->",
                  document, flags=re.DOTALL)


def main() -> None:
    """Use the account's existing CLI session and update only after a valid response."""
    response = subprocess.run(["gh", "api", f"repos/{REPO}/traffic/views"],
                              check=True, text=True, capture_output=True)
    day = datetime.now(timezone.utc).date().isoformat()
    text = snapshot(README.read_text(encoding="utf-8"), json.loads(response.stdout)["uniques"], day)
    README.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
