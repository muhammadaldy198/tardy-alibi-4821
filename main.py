"""Store listing for ExcuseMe!, the late-excuse app, to /output/entry.txt."""

import os

TEXT = """ExcuseMe! writes a boss-ready excuse for being late in one tap, tuned to exactly how late you are. Pick traffic, transit, weather, or pure chaos; slide from believable to gloriously absurd; then copy a send-ready message with a matching timeline.
• 300 excuses, none repeated in a month
• Manager-believability ratings
• Leave-earlier alarms that learn your commute
Download ExcuseMe! and arrive late like it was scheduled."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
