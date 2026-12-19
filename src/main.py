from textnode import TextNode, TextType
from gencontent import generate_pages_recursive
import os
import shutil
import sys
import os

def static_to_public(src = "static", dest = "docs"):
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
    base_path = sys.argv[1] if len(sys.argv) > 1 else "/"
    src = "./content"
    template = "./template.html"
    dest = "./docs"

    static_to_public()
    generate_pages_recursive(src, template, dest, base_path)

main()
