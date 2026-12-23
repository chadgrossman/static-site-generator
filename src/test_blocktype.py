import unittest

from blocktype import *


class TestBlockTypes(unittest.TestCase):
    def test_paragraph(self):
        md = "This is a standard paragraph"
        self.assertEqual(block_to_block_type(md), BlockType.PARAGRAPH)

    def test_heading(self):
        md = "### This is an h3 heading"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)

    def test_quote(self):
        md = "> This is an indented quote"
        self.assertEqual(block_to_block_type(md), BlockType.QUOTE)

    def test_code(self):
        md = """
```
import os
```
"""
        self.assertEqual(block_to_block_type(md.strip()), BlockType.CODE)


if __name__ == "__main__":
    unittest.main()
