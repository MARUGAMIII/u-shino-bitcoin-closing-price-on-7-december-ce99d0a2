import os

ENTRY = (
    "BTC/USDT closes 7 December at $44,286: closes collapsed from "
    "58.9k to 42.3k, the 5 December 40.8k wick flushed late shorts, "
    "and the bounce holds 42k but fades before reclaiming the 45.5k "
    "breakdown; a higher close, no trend reversal."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
