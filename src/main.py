from textnode import TextNode, TextType


def main() -> None:
    dummy_node = TextNode(
        "This is some anchor text", TextType.LINK, "https://www.boot.dev"
    )
    print(dummy_node)
    print("there's just _one thing_".split("_"))


if __name__ == "__main__":
    main()
