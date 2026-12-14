# Bitcoin next Friday: one number, one reason.
# Call set Mon 14 Dec 2026 with BTC near $47,340: the first weekly spot-ETF
# inflow after six outflow weeks, plus a reclaim of the $48,745 weekend high,
# points to short covering into the Friday 18 Dec close.
import os

LINE = (
    "BTC closes Friday, Dec 18 at $49,180, up from $47,340 Monday: "
    "ETFs just took in $571M after six outflow weeks, so reclaiming "
    "$48,745 forces shorts to cover."
)


def write_entry():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
