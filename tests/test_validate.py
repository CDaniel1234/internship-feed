from validate import format_posting

def test_format_posting_with_warnings():
    posting = {
        "company": "CME Group",
        "title": "CTO",
        "lane": "Software Engineering",
        "warnings": []
    }

    display = format_posting(posting)

    assert display == "CME Group - CTO - Software Engineering\n   Warnings: None\n"


