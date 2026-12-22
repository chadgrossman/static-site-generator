import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_image(self):
        node = TextNode(
            "This is an image node", TextType.IMAGE, "https://some-image.com"
        )
        self.assertEqual(
            str(node),
            "TextNode(This is an image node, image, https://some-image.com)",
        )

    def test_italic(self):
        node = TextNode("This is an italic node", TextType.ITALIC)
        self.assertEqual(
            str(node),
            "TextNode(This is an italic node, italic, None)",
        )

    def test_dif_types(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a bold node", TextType.BOLD)
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()

if __name__ == "__main__":
    unittest.main()
