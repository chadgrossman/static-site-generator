from textnode import TextNode, TextType


def main() -> None:
    dummy_node = TextNode(
        "This is some anchor text", TextType.LINK_TEXT, "https://www.boot.dev"
    )
    print(dummy_node)


if __name__ == "__main__":
    main()
