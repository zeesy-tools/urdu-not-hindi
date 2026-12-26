import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).parents[1] / "skills/urdu-not-hindi/scripts/check_hindi.py"


def run(text):
    return subprocess.run([sys.executable, str(SCRIPT)], input=text.encode(), capture_output=True)


class CheckHindi(unittest.TestCase):
    def test_clean_roman_urdu(self):
        self.assertEqual(run("Shukriya, aap ka order kal utar jayega, sirf 2 din.").returncode, 0)

    def test_clean_urdu_script(self):
        self.assertEqual(run("آپ کا شکریہ۔ کیا حال ہے؟").returncode, 0)

    def test_devanagari(self):
        self.assertEqual(run("aap ka मसला hal ho gaya").returncode, 1)

    def test_mixed_inside_one_word(self):
        self.assertEqual(run("کुत्तوں").returncode, 1)

    def test_hindi_word(self):
        result = run("Dhanyavaad dost")
        self.assertEqual(result.returncode, 1)
        self.assertIn(b"shukriya", result.stdout)


if __name__ == "__main__":
    unittest.main()
