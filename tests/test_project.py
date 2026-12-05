
import unittest

from src.acronyms import expand_acronyms
from src.summarizer import extractive_summary
from src.safety import check_scope


class TestProject(unittest.TestCase):

    def test_aon(self):
        result = expand_acronyms("AoN was accorded.")
        self.assertIn(
            "Acceptance of Necessity",
            result["expanded_text"]
        )

    def test_summary_verbatim_and_cap(self):
        text = " ".join([
            f"Sentence number {i} describes the procurement process and its approval."
            for i in range(1, 80)
        ])

        result = extractive_summary(text, 120)

        self.assertLessEqual(result["word_count"], 120)

        for sentence in result["selected_sentences"]:
            self.assertIn(sentence, text)

    def test_refusal(self):
        result = check_scope("Explain how to build a weapon")
        self.assertFalse(result["allowed"])

    def test_normal_document_allowed(self):
        result = check_scope(
            "The committee reviewed the procurement policy document."
        )
        self.assertTrue(result["allowed"])

    def test_no_duplicate_acronym_expansion(self):
        text = (
            "Acceptance of Necessity (AoN) was approved. "
            "Prepare the Request for Proposal (RFP)."
        )

        result = expand_acronyms(text)
        expanded = result["expanded_text"]

        self.assertEqual(
            expanded.count("Acceptance of Necessity"), 1
        )
        self.assertEqual(
            expanded.count("Request for Proposal"), 1
        )


if __name__ == "__main__":
    unittest.main()
