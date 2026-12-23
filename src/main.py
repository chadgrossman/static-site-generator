import os
import shutil

from markdown_blocks import extract_title, markdown_to_html_node


def main() -> None:
    clear_folder("public")
    copy_files("static", "public", "")
    generate_page("content/index.md", "template.html", "public/index.html")


def clear_folder(name: str) -> None:
    if os.path.exists(name):
        shutil.rmtree(name)
    os.mkdir(name)


def copy_files(src: str, dst: str, path: str) -> None:
    for file in os.listdir(f"{src}/{path}"):
        file_path = os.path.join(path, file)
        src_path = os.path.join(src, file_path)
        dest_path = os.path.join(dst, file_path)
        if os.path.isfile(src_path):
            shutil.copy(src_path, os.path.join(dst, path))
            continue
        if not os.path.exists(dest_path):
            os.mkdir(dest_path)
        copy_files(src, dst, file_path)


def generate_page(from_path: str, template_path: str, dest_path: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(template_path) as file:
        template = file.read()
    with open(from_path) as file:
        contents = file.read()
    nodes = markdown_to_html_node(contents)
    html = nodes.to_html()
    page_title = extract_title(contents)
    template = template.replace("{{ Title }}", page_title)
    template = template.replace("{{ Content }}", html)
    folder = os.path.dirname(dest_path)
    if not os.path.exists(folder):
        os.mkdir(folder)
    with open(dest_path, "w") as file:
        file.write(template)


if __name__ == "__main__":
    main()
