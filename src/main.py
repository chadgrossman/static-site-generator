import os
import shutil
import sys

from markdown_blocks import extract_title, markdown_to_html_node


def main() -> None:
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    clear_folder("docs")
    copy_files("static", "docs", "")
    generate_pages_recursive("content", "template.html", "docs", basepath)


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


def generate_pages_recursive(
    from_dir: str, template_path: str, dest_dir: str, basepath: str
):
    for file in os.listdir(from_dir):
        from_path = os.path.join(from_dir, file)
        dest_path = os.path.join(dest_dir, file)
        if os.path.isdir(from_path):
            if not os.path.exists(dest_path):
                os.mkdir(dest_path)
            generate_pages_recursive(from_path, template_path, dest_path, basepath)
            continue
        generate_page(
            from_path, template_path, dest_path.replace(".md", ".html"), basepath
        )


def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str):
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
    if basepath != "/":
        template = template.replace('href="/', f'href="{basepath}')
        template = template.replace('src="/', f'src="{basepath}')
    with open(dest_path, "w") as file:
        file.write(template)


if __name__ == "__main__":
    main()
