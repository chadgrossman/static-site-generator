from __future__ import annotations

from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = None
    BOLD = "b"
    ITALIC = "i"
    CODE = "code"
    LINK = "a"
    IMAGE = "img"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, TextNode):
            return False
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT | TextType.BOLD | TextType.ITALIC | TextType.CODE:
            return LeafNode(text_node.text_type.value, text_node.text)
        case TextType.LINK:
            link = text_node.url or ""
            return LeafNode(text_node.text_type.value, text_node.text, {"href": link})
        case TextType.IMAGE:
            image_props = {
                "src": text_node.url,
                "alt": text_node.text,
            }
            return LeafNode(text_node.text_type.value, "", image_props)
        case _:
            raise AttributeError("Error: invalid text type provided")
