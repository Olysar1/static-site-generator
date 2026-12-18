from markdown_parser import markdown_to_blocks, block_to_block_type, text_to_textnodes, BlockType
from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import text_node_to_html_node
from typing import Literal
import re

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        if block.strip() == "":
            continue

        block_type = block_to_block_type(block)
        
        if block_type == BlockType.HEADING:
            stripped_header, tag = markdown_header_strip(block)
            inline_html = text_to_children(stripped_header)
            children.append(ParentNode(tag, inline_html))
        
        elif block_type == BlockType.CODE:
            stripped_code = markdown_code_strip(block)
            children.append(ParentNode("pre", [LeafNode("code", stripped_code)]))

        elif block_type == BlockType.QUOTE:
            stripped_quote = markdown_quote_strip(block)
            inline_html = text_to_children(stripped_quote)
            children.append(ParentNode("blockquote", inline_html))

        elif block_type == BlockType.UNORDERED_LIST:
            ul_children = markdown_li_items(block, block_type)
            children.append(ParentNode("ul", ul_children))

        elif block_type == BlockType.ORDERED_LIST:
            ol_children = markdown_li_items(block, block_type)
            children.append(ParentNode("ol", ol_children))
            
        else:
            normalized_paragraph = markdown_paragraph_normalized(block)
            inline_html = text_to_children(normalized_paragraph)
            children.append(ParentNode("p", inline_html))

    return ParentNode('div', children)

def text_to_children(text: str) -> list[HTMLNode]:
    html_nodes = []
    text_nodes = text_to_textnodes(text)

    for text_node in text_nodes:
        html_nodes.append(text_node_to_html_node(text_node))

    return html_nodes
    
def markdown_header_regex_match(header: str, level: int) -> bool:
    return bool(re.match(rf"^\n?\#{{{level}}}\s", header))

def markdown_header_strip(header: str) -> tuple[str, str]:
    if markdown_header_regex_match(header, 1):
        return header.removeprefix("# "), "h1"
    elif markdown_header_regex_match(header, 2):
        return header.removeprefix("## "), "h2"
    elif markdown_header_regex_match(header, 3):
        return header.removeprefix("### "), "h3"
    elif markdown_header_regex_match(header, 4):
        return header.removeprefix("#### "), "h4"
    elif markdown_header_regex_match(header, 5):
        return header.removeprefix("##### "), "h5"
    else:
        return header.removeprefix("###### "), "h6"

def markdown_code_strip(block: str) -> str:
    lines = block.removeprefix("```").removesuffix("```").strip().splitlines()
    return "\n".join([line.strip() for line in lines]) + "\n"

def markdown_quote_strip(quote: str) -> str:
    lines = list(map(lambda line: re.sub(r"^>\s*", "", line.strip()), quote.splitlines()))
    return " ".join(lines)

def markdown_li_items(block: str, block_type: Literal[BlockType.UNORDERED_LIST, BlockType.ORDERED_LIST]) -> list[HTMLNode]:
    li_items = []
    regex_by_block_type = r"^- " if block_type == BlockType.UNORDERED_LIST else r"^\d+. "
    for line in block.splitlines():
        text = re.sub(regex_by_block_type, "", line.strip())
        li_items.append(ParentNode("li", text_to_children(text)))

    return li_items

def markdown_paragraph_normalized(paragraph: str) -> str:
    split_paragraph_lines = paragraph.splitlines()
    stripped_paragraph_lines = list(map(lambda line: line.strip(), split_paragraph_lines))

    return " ".join(stripped_paragraph_lines)
