from enum import Enum

class TextType(Enum):
    TEXT = 'text'
    BOLD_TEXT = 'bold_text'
    ITALIC_TEXT = 'italic_text'
    CODE_TEXT = 'code_text'
    LINK_TEXT = 'link_text'
    IMAGE_LINK_TEXT = 'image_link_text'

class TextNode:
    text: str
    text_type: TextType
    url: str | None = None

    def __init__(self, text: str, text_type: TextType, url: str | None = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: "TextNode"):
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
