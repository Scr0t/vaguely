import json
import unittest
from datetime import datetime
from pathlib import Path

WORDS_PER_QUESTION = 10
QUESTIONS_PER_DAY = 3

with open(Path(__file__).parent / "questions.json", encoding="utf-8") as f:
    DAYS = json.load(f)


def all_questions():
    """Yield (label, question) for every question, e.g. ("2026-12-18 #2", {...})."""
    for day in DAYS:
        for number, question in enumerate(day["questions"], start=1):
            yield f"{day['date']} #{number}", question


class TestQuestions(unittest.TestCase):

    def test_every_question_is_ten_words(self):
        for label, q in all_questions():
            with self.subTest(label):
                count = len(q["text"].split(" "))
                self.assertEqual(
                    count, WORDS_PER_QUESTION,
                    f"has {count} words: {q['text']!r}",
                )

    def test_no_stray_spaces(self):
        for label, q in all_questions():
            with self.subTest(label):
                text = q["text"]
                self.assertEqual(text, text.strip(), "starts or ends with a space")
                self.assertNotIn("  ", text, "contains a double space")

    def test_every_question_has_answers(self):
        for label, q in all_questions():
            with self.subTest(label):
                self.assertIsInstance(q.get("answers"), list, '"answers" must be a list')
                self.assertTrue(q["answers"], '"answers" is empty')
                for answer in q["answers"]:
                    self.assertTrue(answer.strip(), "contains a blank answer")

    def test_answers_are_lowercase_and_trimmed(self):
        for label, q in all_questions():
            with self.subTest(label):
                for answer in q["answers"]:
                    self.assertEqual(answer, answer.lower().strip(), f"{answer!r} should be lowercase")

    def test_every_day_has_three_questions(self):
        for day in DAYS:
            with self.subTest(day["date"]):
                self.assertEqual(len(day["questions"]), QUESTIONS_PER_DAY)

    def test_dates_are_valid_and_unique(self):
        dates = [day["date"] for day in DAYS]
        for date in dates:
            with self.subTest(date):
                datetime.strptime(date, "%Y-%m-%d")
        self.assertEqual(len(dates), len(set(dates)), "a date appears more than once")


if __name__ == "__main__":
    unittest.main()
