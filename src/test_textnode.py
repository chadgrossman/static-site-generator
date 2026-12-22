import unittest

from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a b node", TextType.BOLD)
        node2 = TextNode("This is a b node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_image(self):
        node = TextNode("This is an img node", TextType.IMAGE, "https://some-image.com")
        self.assertEqual(
            str(node),
            "TextNode(This is an img node, img, https://some-image.com)",
        )

    def test_italic(self):
        node = TextNode("This is an i node", TextType.ITALIC)
        self.assertEqual(
            str(node),
            "TextNode(This is an i node, i, None)",
        )

    def test_dif_types(self):
        node = TextNode("This is a None node", TextType.TEXT)
        node2 = TextNode("This is a b node", TextType.BOLD)
        self.assertNotEqual(node, node2)


class TestTextNodeToHTMLNode(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

    def test_link(self):
        node = TextNode("This is a link", TextType.LINK, "https://boot.dev/")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link")
        self.assertEqual(html_node.props, {"href": "https://boot.dev/"})

    def test_image(self):
        node = TextNode(
            "This is an image",
            TextType.IMAGE,
            "https://www.boot.dev/img/bootdev-logo-full-240.webp",
        )
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {
                "src": "https://www.boot.dev/img/bootdev-logo-full-240.webp",
                "alt": "This is an image",
            },
        )


if __name__ == "__main__":
    unittest.main()
