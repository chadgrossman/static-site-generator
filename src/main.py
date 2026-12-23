import os
import shutil


def main() -> None:
    clear_folder("public")
    copy_files("static", "public", "")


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
            print(file_path)
            shutil.copy(src_path, os.path.join(dst, path))
            continue
        if not os.path.exists(dest_path):
            os.mkdir(dest_path)
        copy_files(src, dst, file_path)


if __name__ == "__main__":
    main()
