from textnode import TextNode, TextType
from gencontent import generate_pages_recursive
import os
import shutil

def static_to_public(src = "static", dest = "public"):
    if os.path.exists(dest):
        shutil.rmtree(dest)
    os.mkdir(dest)
    content = os.listdir(src)
    for c in content:
        new_src_path = os.path.join(src, c)
        new_dest_path = os.path.join(dest, c)
        is_src_directory = not os.path.isfile(new_src_path)
        if is_src_directory:

            os.mkdir(new_dest_path)
            static_to_public(new_src_path, new_dest_path)
        else:
            shutil.copy(new_src_path, dest)

def main():
    static_to_public()
    generate_pages_recursive("./content", "./template.html", "./public")

main()
