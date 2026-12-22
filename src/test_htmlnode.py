import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestTextNode(unittest.TestCase):
    def test_repr(self):
        node = HTMLNode("p", "this is a paragraph", None, {"class": "grid"})
        self.assertEqual(
            str(node), "HTMLNode(p, this is a paragraph, None, {'class': 'grid'})"
        )

    def test_props(self):
        node = HTMLNode("p", "this is a paragraph", None, {"class": "grid"})
        props_html = node.props_to_html()
        self.assertEqual(props_html, ' class="grid"')

    def test_expected_error(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_self()

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(), '<a href="https://www.google.com">Click me!</a>'
        )

    def test_leaf_to_html_h1(self):
        node = LeafNode("h1", "Top Heading", {"style": "color: red"})
        self.assertEqual(node.to_html(), '<h1 style="color: red">Top Heading</h1>')

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_parent_no_tag(self):
        child_node = LeafNode("b", "child")
        node = ParentNode("", [child_node])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_no_children(self):
        node = ParentNode("div", [])
        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()
