import unittest

from fastapi import HTTPException

from main import Review, predict
from preprocessing import clean_text


class ReviewTests(unittest.TestCase):
    def test_cleaning(self):
        self.assertEqual(clean_text("Great!<br>Movie"), "great movie")

    def test_empty_and_unknown_inputs(self):
        for text in ("   ", "123!", "the and is"):
            with self.assertRaises(HTTPException):
                predict(Review(review=text))

    def test_model_and_vocabulary_work_together(self):
        for text, expected in [("Excellent movie, wonderful acting", "positive"),
                               ("Terrible boring movie, awful acting", "negative")]:
            self.assertEqual(predict(Review(review=text))["prediction"], expected)
