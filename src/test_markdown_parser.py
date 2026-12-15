import unittest
from textnode import TextNode, TextType
from markdown_parser import split_nodes_delimiter, extract_markdown_images, extract_markdown_links

class TestTextNode(unittest.TestCase):
    def test_split_nodes_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.CODE_TEXT)
        self.assertEqual(new_nodes, [node])

    def test_split_nodes_missing_delimiter(self):
        with self.assertRaises(ValueError) as ctx:
            node = TextNode("This is a **missing bold delimiter", TextType.TEXT)
            new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD_TEXT)
        self.assertEqual(str(ctx.exception), f"There is either no closing or opening delimiter: '**' in '{node}'")

    def test_split_nodes_bold(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE_TEXT)
        expected_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE_TEXT),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected_nodes)
    
    def test_split_nodes_italic(self):
        node = TextNode("This is text with a _italic block_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC_TEXT)
        expected_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("italic block", TextType.ITALIC_TEXT),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_nodes_multiple(self):
        node = TextNode("This is a first text with a `code` word", TextType.TEXT)
        node2 = TextNode("This is a second text with a `code` word", TextType.TEXT)
        node3 = TextNode("This is a `third` text with two `code` words", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node, node2, node3], "`", TextType.CODE_TEXT)
        expected_nodes = [
            TextNode("This is a first text with a ", TextType.TEXT),
            TextNode("code", TextType.CODE_TEXT),
            TextNode(" word", TextType.TEXT),
            TextNode("This is a second text with a ", TextType.TEXT),
            TextNode("code", TextType.CODE_TEXT),
            TextNode(" word", TextType.TEXT),
            TextNode("This is a ", TextType.TEXT),
            TextNode("third", TextType.CODE_TEXT),
            TextNode(" text with two ", TextType.TEXT),
            TextNode("code", TextType.CODE_TEXT),
            TextNode(" words", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_extract_markdown_images(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        result = extract_markdown_images(text)
        expected_result = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        self.assertListEqual(result, expected_result)


    def test_extract_markdown_links(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        result = extract_markdown_links(text)
        expected_result = [("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")]
        self.assertListEqual(result, expected_result)

    if __name__ == "__main__":
        unittest.main()
