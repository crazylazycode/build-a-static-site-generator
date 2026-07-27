import unittest

from htmlnode import HtmlNode


class TestHtmlNode(unittest.TestCase):
    def test_props_to_html_single(self):
        node = HtmlNode("a", "Click here", props={"href": "https://www.google.com"})
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com"')

    def test_props_to_html_multiple(self):
        node = HtmlNode(
            "a",
            "Click here",
            props={"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.props_to_html(), ' href="https://www.google.com" target="_blank"'
        )

    def test_props_to_html_none(self):
        node = HtmlNode("p", "Hello world")
        self.assertEqual(node.props_to_html(), "")

    def test_default_values(self):
        node = HtmlNode()
        self.assertIsNone(node.tag)
        self.assertIsNone(node.value)
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_repr(self):
        node = HtmlNode("p", "Hello", None, {"class": "text"})
        self.assertEqual(repr(node), "HtmlNode(p, Hello, children: None, {'class': 'text'})")


if __name__ == "__main__":
    unittest.main()
