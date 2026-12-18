from enum import Enum
from textnode import TextNode, TextType
import re

class BlockType(Enum):
    PARAGRAPH = 'paragraph'
    HEADING = 'heading'
    CODE = 'code'
    QUOTE = 'quote'
    UNORDERED_LIST = 'unordered_list'
    ORDERED_LIST = 'ordered_list'

def block_to_block_type(block: str) -> BlockType:
    if re.match(r"^(\#{1,6}\s{1})", block):
        return BlockType.HEADING
    elif re.match(r"^\`{3}[\s\S]*\`{3}$", block):
        return BlockType.CODE
    elif re.match(r"^(?:>.*\n?)+", block):
        return BlockType.QUOTE
    elif block.startswith("-"):
        lines = list(filter(str.strip, block.splitlines()))
        for line in lines:
            if not re.match(r"^\- ", line):
                break
        return BlockType.UNORDERED_LIST
    elif block.startswith("1"):
        lines = list(filter(str.strip, block.splitlines()))
        for i, line in enumerate(lines, start = 1):
            if not re.match(rf"^{i}\. ", line):
                break
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    result = []

    for block in blocks:
        if block == "":
            continue
        result.append(block.strip())
    return result

def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD_TEXT)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC_TEXT)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE_TEXT)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []

    for index, node in enumerate(old_nodes):
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        chunks = node.text.split(delimiter)
        
        if len(chunks) % 2 == 0:
            raise ValueError(f"There is either no closing or opening delimiter: '{delimiter}' in '{node}'")

        result.extend(list(map(lambda pair:  TextNode(pair[1], TextType.TEXT) if pair[0] % 2 == 0 else TextNode(pair[1], text_type), enumerate(chunks))))

    return result

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[(.*?)\]\((.*?)\)", text)

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            result.append(old_node)
            continue
        node_text = old_node.text
        node_images = extract_markdown_images(node_text)
        if len(node_images) == 0:
            result.append(old_node)
            continue
        for image in node_images:
            chunks = node_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(chunks) != 2:
                raise ValueError("image section not closed")
            if chunks[0] != "":
                result.append(TextNode(chunks[0], TextType.TEXT))
            result.append(TextNode(image[0], TextType.IMAGE_LINK_TEXT, image[1]))
            node_text = chunks[1]
        if node_text != "":
            result.append(TextNode(node_text, TextType.TEXT))
        
    return result

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            result.append(old_node)
            continue
        node_text = old_node.text
        node_links = extract_markdown_links(node_text)
        if len(node_links) == 0:
            result.append(old_node)
            continue
        for link in node_links:
            chunks = node_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(chunks) != 2:
                raise ValueError("link section not closed")
            if chunks[0] != "":
                result.append(TextNode(chunks[0], TextType.TEXT))
            result.append(TextNode(link[0], TextType.LINK_TEXT, link[1]))
            node_text = chunks[1]
        if node_text != "":
            result.append(TextNode(node_text, TextType.TEXT))
    
    return result

