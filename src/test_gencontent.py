import unittest
from gencontent import extract_title

class TestGencontent(unittest.TestCase):
    def test_extract_title(self):
        markdown = """
        # Title of a markdown

        and some other **blocks**

        """

        title = extract_title(markdown)
        self.assertEqual(
            title,
            "Title of a markdown"
        )


    if __name__ == "__main__":
        unittest.main()    
