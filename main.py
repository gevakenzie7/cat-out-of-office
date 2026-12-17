import os

ENTRY = (
    "Out of office: Dave's on vacation until Monday, I'm covering, "
    "and I already knocked his 'urgent' folder off the desk into the litter box."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.endswith("litter box."), "sting stays last"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
