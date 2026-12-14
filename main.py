"""Emit today's tiny invented holiday.

Almost counts today: the draft sent, the class booked, the
good cheese finally eaten instead of saved for a better day.
One fixed line, written identically on every single run.
"""

from os import environ, makedirs
from os.path import join

HOLIDAY = (
    "National Almost Day: do one thing you nearly did — send the "
    "draft, book the class, eat the good cheese you were saving "
    "for a better day."
)


def celebrate() -> None:
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(HOLIDAY)


if __name__ == "__main__":
    celebrate()
