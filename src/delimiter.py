import re

from textnode import *


def text_to_textnodes(text) -> list[TextNode]:
    text_nodes = [TextNode(text, TextType.TEXT)]
    text_nodes = split_nodes_delimiter(text_nodes, "**", TextType.BOLD)
    text_nodes = split_nodes_delimiter(text_nodes, "_", TextType.ITALIC)
    text_nodes = split_nodes_delimiter(text_nodes, "`", TextType.CODE)
    text_nodes = split_nodes_link(text_nodes)
    text_nodes = split_nodes_image(text_nodes)
    return text_nodes


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue

        split_text = node.text.split(delimiter)
        if len(split_text) % 2 == 0:
            raise ValueError("invalid markdwon: closing tag not found")
        for i in range(len(split_text)):
            substring = split_text[i]
            if not substring:
                continue
            elif i % 2 == 0:
                new_nodes.append(TextNode(substring, TextType.TEXT))
            else:
                new_nodes.append(TextNode(substring, text_type))
    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        remaining = node.text
        extracted = extract_markdown_images(remaining)
        for alt, link in extracted:
            link_removed = remaining.split(f"![{alt}]({link})", maxsplit=1)
            if link_removed[0] != "":
                new_nodes.append(TextNode(link_removed[0], TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.IMAGE, link))
            remaining = link_removed[1]
        if remaining != "":
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        remaining = node.text
        extracted = extract_markdown_links(remaining)
        for anchor, link in extracted:
            # Look into re.finditer and match.start() / match.end()
            link_removed = remaining.split(f"[{anchor}]({link})", maxsplit=1)
            if link_removed[0] != "":
                new_nodes.append(TextNode(link_removed[0], TextType.TEXT))
            new_nodes.append(TextNode(anchor, TextType.LINK, link))
            remaining = link_removed[1]
        if remaining != "":
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    return new_nodes


def extract_markdown_images(text) -> list[tuple[str, str]]:
    images = []
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    for match in matches:
        images.append((match[0], match[1]))
    return images


def extract_markdown_links(text) -> list[tuple[str, str]]:
    links = []
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    for match in matches:
        links.append((match[0], match[1]))
    return links


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = []
    for block in markdown.split("\n\n"):
        if block == "" or block == "\n":
            continue
        blocks.append(block.strip())
    return blocks
