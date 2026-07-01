import io
import unittest

from csv_sentiment import classify_texts, find_text_column, read_tweet_texts, summarize_rows


class CsvSentimentTests(unittest.TestCase):
    def test_find_text_column_accepts_common_export_names(self):
        self.assertEqual(find_text_column(["id", "full_text"]), "full_text")

    def test_read_tweet_texts_skips_blank_rows(self):
        csv_file = io.BytesIO(b"id,tweet\n1,Great launch\n2,\n3,Needs work\n")

        self.assertEqual(read_tweet_texts(csv_file), ["Great launch", "Needs work"])

    def test_classify_texts_normalizes_labels(self):
        def analyzer(text):
            return [{"label": "POSITIVE" if "Great" in text else "NEGATIVE"}]

        rows = classify_texts(["Great launch", "Needs work"], analyzer)

        self.assertEqual(summarize_rows(rows), {"positive": 1, "negative": 1, "neutral": 0})


if __name__ == "__main__":
    unittest.main()
