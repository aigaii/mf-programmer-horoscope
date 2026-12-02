import os

HOROSCOPE_LINE = (
    "Scorpio: A forgotten voice from your past will return this week to haunt "
    'you\u2014specifically, your own 2022 commit message reading "temp fix, clean up Monday."'
)


def emit_horoscope() -> None:
    assert 1 <= len(HOROSCOPE_LINE) <= 159
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(HOROSCOPE_LINE)


if __name__ == "__main__":
    emit_horoscope()
