import os

# One packet's Yelp review of its 2am owner, kept under 199 characters.
REVIEW = (
    "★★☆☆☆ Third packet this week, 2:07am, boiled in yesterday's "
    "unwashed mug over a 9am deadline — he calls me 'emergency dinner,' "
    "but I'm the only plan he's kept all semester."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
