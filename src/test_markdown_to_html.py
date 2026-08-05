import unittest

from src.markdown_to_html import markdown_to_html_node


class TestMarkdownToHtml(unittest.TestCase):
    def test_paragraphs(self):
        md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings_and_lists(self):
        md = """
# Heading 1

- First item
- Second item with **bold**

1. Ordered item 1
2. Ordered item 2
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><h1>Heading 1</h1><ul><li>First item</li><li>Second item with <b>bold</b></li></ul><ol><li>Ordered item 1</li><li>Ordered item 2</li></ol></div>"
        self.assertEqual(html, expected)

    def test_blockquote(self):
        md = """
> Quote line 1
> Quote line 2 with _italics_
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><blockquote>Quote line 1 Quote line 2 with <i>italics</i></blockquote></div>"
        self.assertEqual(html, expected)


if __name__ == "__main__":
    unittest.main()
