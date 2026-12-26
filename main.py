"""World prediction for 2030 — one-line entry."""

# Even dreams will upsell you by 2030.
ENTRY = "By 2030 you'll pay a subscription to skip the ads in your dreams, and the free tier will know your fears."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
