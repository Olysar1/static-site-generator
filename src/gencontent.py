from markdown_to_html import markdown_to_html_node, markdown_to_blocks
import os
import re
import pathlib
import sys

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, base_path: str):
    contents = os.listdir(dir_path_content)
    
    for content in contents:
        is_md_file = content.endswith(".md")
        src_path = os.path.join(dir_path_content, content) 
        dest_path = os.path.join(dest_dir_path, content)

        if os.path.isfile(src_path) and not is_md_file:
            continue

        if os.path.isfile(src_path):
            generate_page(src_path, template_path, dest_path[:-2] + "html", base_path)
        else:
            generate_pages_recursive(src_path, template_path, dest_path, base_path)

def generate_page(from_path: str, template_path: str, dest_path: str, base_path: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    md = ""
    template = ""

    with (
        open(from_path) as md_content,
        open(template_path) as template_content,
    ):
        md = md_content.read()
        template = template_content.read()

    html_string = markdown_to_html_node(md).to_html()
    page_title = extract_title(md)
    
    new_template = template.replace("{{ Title }}", page_title, 1).replace("{{ Content }}", html_string, 1)
    if base_path != "/":
        new_template = new_template.replace('href="/', f'href="{base_path}').replace('src="/', f'src="{base_path}')
    
    os.makedirs(os.path.dirname(dest_path), exist_ok = True)
    with open(dest_path, "w") as dest_file:
        dest_file.write(new_template)

def extract_title(markdown: str):
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        if re.match(r"^\# ", block):
            return block.removeprefix("# ")
        continue
    raise ValueError("h1 tag was not found")
