import json

with open("examples/example-feed.json") as f:
    feed = json.load(f)

print(feed.keys())
print(feed['postings'][1]['feed_id'])

