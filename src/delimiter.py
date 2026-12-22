import re

from textnode import *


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
