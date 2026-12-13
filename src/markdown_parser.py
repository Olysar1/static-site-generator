from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []

    for index, node in enumerate(old_nodes):
        chunks = node.text.split(delimiter)
        
        if len(chunks) % 2 == 0:
            raise ValueError(f"There is either no closing or opening delimiter: '{delimiter}' in '{node}'")

        result.extend(list(map(lambda pair:  TextNode(pair[1], TextType.TEXT) if pair[0] % 2 == 0 else TextNode(pair[1], text_type), enumerate(chunks))))

    return result
