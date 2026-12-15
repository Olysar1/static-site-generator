from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []

    for index, node in enumerate(old_nodes):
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
    node_image_lists = list(map(lambda node: extract_markdown_images(node.text), old_nodes))

    for index, node_image_list in enumerate(node_image_lists):
        node = old_nodes[index]
        node_text = node.text
        for node_image in node_image_list:
            markdown_image_delimiter = f"![{node_image[0]}]({node_image[1]})"
            chunks = node_text.split(markdown_image_delimiter, 1)
            node_text = chunks[1]
            result.extend([TextNode(chunks[0], TextType.TEXT), TextNode(node_image[0], TextType.IMAGE_LINK_TEXT, node_image[1])])
    
    return result

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    node_link_lists = list(map(lambda node: extract_markdown_links(node.text), old_nodes))

    for index, node_link_list in enumerate(node_link_lists):
        node = old_nodes[index]
        node_text = node.text
        for node_link in node_link_list:
            markdown_link_delimiter = f"[{node_link[0]}]({node_link[1]})"
            chunks = node_text.split(markdown_link_delimiter, 1)
            node_text = chunks[1]
            result.extend([TextNode(chunks[0], TextType.TEXT), TextNode(node_link[0], TextType.LINK_TEXT, node_link[1])])
    
    return result

