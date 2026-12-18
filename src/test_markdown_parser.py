import unittest
from textnode import TextNode, TextType
from markdown_parser import BlockType, split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes, markdown_to_blocks, block_to_block_type

class TestMarkdownParser(unittest.TestCase):
    def test_split_nodes_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.TEXT)
        self.assertEqual(new_nodes, [node])

    def test_split_nodes_missing_delimiter(self):
        with self.assertRaises(ValueError) as ctx:
            node = TextNode("This is a **missing bold delimiter", TextType.TEXT)
            new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD_TEXT)
        self.assertEqual(str(ctx.exception), f"There is either no closing or opening delimiter: '**' in '{node}'")

    def test_split_nodes_code(self):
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

    def test_split_nodes_image(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE_LINK_TEXT, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_nodes_image_single(self):
        node = TextNode(
            "![image](https://www.example.COM/IMAGE.PNG)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE_LINK_TEXT, "https://www.example.COM/IMAGE.PNG"),
            ],
            new_nodes,
        )

    def test_split_nodes_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE_LINK_TEXT, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE_LINK_TEXT, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_nodes_link(self):
        node = TextNode("This is text with a [link](https://www.youtube.com/watch?v=tANlIUnFNLs) and another [second link](https://www.youtube.com/watch?v=SyDrAH5jrqw)", TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK_TEXT, "https://www.youtube.com/watch?v=tANlIUnFNLs"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK_TEXT, "https://www.youtube.com/watch?v=SyDrAH5jrqw"),
            ],
            new_nodes,
        )

    def test_text_to_textnodes(self):
        markdown_text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"

        new_nodes = text_to_textnodes(markdown_text)
        self.assertListEqual(
                [
                    TextNode("This is ", TextType.TEXT),
                    TextNode("text", TextType.BOLD_TEXT),
                    TextNode(" with an ", TextType.TEXT),
                    TextNode("italic", TextType.ITALIC_TEXT),
                    TextNode(" word and a ", TextType.TEXT),
                    TextNode("code block", TextType.CODE_TEXT),
                    TextNode(" and an ", TextType.TEXT),
                    TextNode("obi wan image", TextType.IMAGE_LINK_TEXT, "https://i.imgur.com/fJRm4Vk.jpeg"),
                    TextNode(" and a ", TextType.TEXT),
                    TextNode("link", TextType.LINK_TEXT, "https://boot.dev"),
                ],
                new_nodes
            )

    def test_markdown_to_blocks(self):
        markdown = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        new_blocks = markdown_to_blocks(markdown)

        self.assertEqual(
            new_blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


    def test_markdown_to_blocks_empty_line(self):
        markdown = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        new_blocks = markdown_to_blocks(markdown)

        self.assertEqual(
            new_blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_block_to_block_type_heading(self):
        block_type = block_to_block_type("## this is a heading")
        self.assertEqual(block_type, BlockType.HEADING)

    def test_block_to_block_type_heading_extra_char(self):
        block_type = block_to_block_type("######## this is a heading with a wrong start")
        self.assertNotEqual(block_type, BlockType.HEADING)

    def test_block_to_block_type_code(self):
        block_type = block_to_block_type("""```
this is a code block with


multiple lines
```
""")
        self.assertEqual(block_type, BlockType.CODE)


    def test_block_to_block_type_quote(self):
        block_type = block_to_block_type(""">This is a quote

> with optional space after mark
>end of quote
""")
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_block_to_block_type_ul(self):
        block_type = block_to_block_type("""- this is a valid
- unordered list

- in markdown
""")
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_ol(self):
        block_type = block_to_block_type("""1. ordered list item 1

2. ordered list item 2
3. ordered list item 3
""")
        self.assertEqual(block_type, BlockType.ORDERED_LIST)

    if __name__ == "__main__":
        unittest.main()
