import unittest

from block_markdown import block_to_block_type, markdown_to_blocks
from constants import BlockType


class TestMarkdownToHTML(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_newlines(self):
        md = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    # block_to_block_types test cases
    def test_heading_levels(self):
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### Heading 3"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Heading 6"), BlockType.HEADING)

    def test_invalid_heading(self):
        self.assertEqual(block_to_block_type("#NoSpace"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("####### Heading 7"), BlockType.PARAGRAPH)

    def test_code_block(self):
        code_block = "```\nprint('hello world')\n```"
        self.assertEqual(block_to_block_type(code_block), BlockType.CODE)

    def test_quote_block(self):
        quote_block = "> Quote Line 1\n> Quote Line 2\n> Quote Line 3"
        self.assertEqual(block_to_block_type(quote_block), BlockType.QUOTE)

    def test_invalid_quote_block(self):
        quote_block = "> Quote Line 1\n>Quote Line 2\n"
        self.assertEqual(block_to_block_type(quote_block), BlockType.PARAGRAPH)

    def test_unordered_list_block(self):
        unordered_block = "- Item 1\n- Item 2\n- Item 3"
        self.assertEqual(block_to_block_type(unordered_block), BlockType.UNORDERED_LIST)

    def test_invalid_unordered_list_block(self):
        invalid_unordered_block = "- Item 1\n-Item 2\n- Item 3"
        self.assertEqual(
            block_to_block_type(invalid_unordered_block), BlockType.PARAGRAPH
        )

    def test_ordered_list_block(self):
        ordered_block = "1. First 1\n2. Second\n3. Third"
        self.assertEqual(block_to_block_type(ordered_block), BlockType.ORDERED_LIST)

    def test_invalid_ordered_list_block(self):
        invalid_ordered_block = "1. First\n2.Second\n3. Third"
        self.assertEqual(
            block_to_block_type(invalid_ordered_block), BlockType.PARAGRAPH
        )

    def test_paragraph_block(self):
        text = "Just a standard paragraph with no special markdown symbols."
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
