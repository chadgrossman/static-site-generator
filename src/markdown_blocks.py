import re
from enum import Enum

from htmlnode import *
from markdown_inline import text_to_textnodes
from textnode import text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "p"
    HEADING = "h"
    CODE = "```"
    QUOTE = ">"
    ULIST = "ul"
    OLIST = "ol"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = []
    for block in markdown.split("\n\n"):
        if block == "" or block == "\n":
            continue
        blocks.append(block.strip())
    return blocks


def block_to_block_type(block: str) -> BlockType:
    if re.match(r"(#{1,6}\s)", block):
        return BlockType.HEADING

    lines = block.split("\n")
    if len(lines) > 1 and lines[0] == "```" and lines[-1] == "```":
        return BlockType.CODE
    if block.startswith("> "):
        for line in lines:
            if not line.startswith("> "):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.ULIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.OLIST
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        match block_to_block_type(block):
            case BlockType.HEADING:
                children.extend([format_header_block(block)])
            case _:
                raise ValueError("invalid block type")
    page = ParentNode("div", children, None)
    return page


def format_header_block(md: str) -> ParentNode:
    header_size = min(md.count("#"), 6)
    if header_size == 0:
        raise ValueError("invalid markdown: header character not found")
    children = format_child_text(md[header_size + 1 :])
    return ParentNode(f"h{header_size}", children, None)


def format_child_text(md: str) -> list[LeafNode]:
    text_nodes = text_to_textnodes(md)
    return [text_node_to_html_node(x) for x in text_nodes]
