import json

def load_feed(path):
    with open(path, encoding="utf-8") as f:
        feed = json.load(f)

    return feed

def format_posting(posting):

    if posting["warnings"]:
        warning_str = ", ".join(posting["warnings"])
    else:
        warning_str = "None"

    return f"{posting['company']} - {posting['title']} - {posting['lane']}\n   Warnings: {warning_str}\n"

def main():
    feed = load_feed("examples/example-feed.json")

    print(f" Feed Date: {feed['feed_date']} | Day: {feed['day_type']} | {len(feed['postings'])} postings \n" )

    for posting in feed["postings"]:
        print(format_posting(posting))


if __name__ == "__main__":
    main()