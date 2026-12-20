import os
import unittest
from unittest.mock import Mock, patch

import twitter_scraper as scraper


@patch.dict(os.environ, {"SCRAPER_X_PROVIDER": "blipbird", "BLIPBIRD_API_KEY": "test",
                         "TWITTERAPI_IO_KEY": "old"}, clear=True)
@patch("twitter_scraper.time.sleep")
@patch("twitter_scraper.requests.get")
@patch("twitter_scraper.pd.DataFrame")
class ScraperTest(unittest.TestCase):
    def test_columns_and_cursor(self, frame, get, sleep):
        tweet = {"id": "21", "author": {"userName": "desk", "name": "Desk"},
                 "text": "news", "createdAt": "today", "likeCount": 3, "retweetCount": 1}
        get.return_value.status_code = 200
        get.return_value.json.return_value = {
            "tweets": [tweet], "has_next_page": True, "next_cursor": "next",
        }
        scraper.scrape_twitter_data()
        self.assertEqual(get.call_count, 2)
        url = get.call_args.args[0]
        opts = get.call_args.kwargs
        self.assertEqual(url, "https://api.blipbird.com/twitter/tweet/advanced_search")
        self.assertFalse(opts["allow_redirects"])
        self.assertEqual(opts["headers"]["X-API-Key"], "test")
        self.assertTrue(opts["params"]["query"].endswith(") lang:id"))
        self.assertEqual(opts["params"]["cursor"], "next")
        row = frame.call_args.args[0][0]
        self.assertEqual((row["Username"], row["Likes"], row["Retweets"]), ("desk", 3, 1))
        self.assertEqual(row["Url"], "https://twitter.com/desk/status/21")
        frame.return_value.to_excel.assert_called_once()

    def test_missing_key_then_rate_limit(self, frame, get, sleep):
        del os.environ["BLIPBIRD_API_KEY"]
        scraper.scrape_twitter_data()
        get.assert_not_called()
        os.environ["BLIPBIRD_API_KEY"] = "test"
        get.return_value = Mock(status_code=429)
        scraper.scrape_twitter_data()
        self.assertEqual(get.call_count, 4)
        self.assertEqual(sleep.call_count, 3)
        frame.assert_not_called()

    def test_legacy_columns_and_local_limit(self, frame, get, sleep):
        del os.environ["SCRAPER_X_PROVIDER"]
        get.return_value.status_code = 200
        get.return_value.json.return_value = {"tweets": [
            {"id_str": "42", "user": {"username": "old"}, "favorite_count": 8}
        ] * 501}
        scraper.scrape_twitter_data()
        self.assertEqual(get.call_args.kwargs["headers"]["X-API-Key"], "old")
        self.assertEqual(len(frame.call_args.args[0]), 500)
        self.assertEqual(frame.call_args.args[0][0]["Likes"], 8)
