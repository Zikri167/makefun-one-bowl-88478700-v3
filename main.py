import os

ENTRY = (
    "Buffalo chicken dip bowl: shred rotisserie chicken, stir in "
    "yogurt, cottage cheese, hot buffalo sauce & cheddar; microwave "
    "till molten, scoop with celery (~48g protein, 4 min)."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
