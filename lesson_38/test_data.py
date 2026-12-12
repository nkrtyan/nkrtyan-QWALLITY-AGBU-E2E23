url = "https://www.duckduckgo.com"
phrase = "Panda"
negative_phrase = "#@%ndwjd"

test_cases = [
    {
        "id": "negative_gibberish_search",
        "phrase": negative_phrase,
        "expect_results": False,
    },
    {
        "id": "positive_panda_search",
        "phrase": phrase,
        "expect_results": True,
    },
]