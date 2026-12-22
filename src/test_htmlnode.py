import unittest

from htmlnode import HTMLNode


class TestTextNode(unittest.TestCase):
    def test_repr(self):
        node = HTMLNode("p", "this is a paragraph", None, {"class": "grid"})
        expected = "HTMLNode(p, this is a paragraph, None, {'class': 'grid'})"
        print()
        print(f"Expected: {expected}")
        print(f"Actual:   {node}")
        self.assertEqual(str(node), expected)

    def test_props(self):
        node = HTMLNode("p", "this is a paragraph", None, {"class": "grid"})
        props_html = node.props_to_html()
        expected = ' class="grid"'
        print()
        print(f"Expected: {expected}")
        print(f"Actual:   {props_html}")
        self.assertEqual(props_html, expected)

    def test_expected_error(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_self()
