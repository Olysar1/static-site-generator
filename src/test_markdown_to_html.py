import unittest
from markdown_to_html import markdown_to_html_node

class TestMarkdownToHTML(unittest.TestCase):
    def test_heading(self):
        md = """
    ## A heading with **bold** text
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
                html,
                "<div><h2>A heading with <b>bold</b> text</h2></div>",
                )

    def test_quote(self):
        md = """
    > This is a quote
    > with **bold** text
    > across two lines
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
                html,
                "<div><blockquote>This is a quote with <b>bold</b> text across two lines</blockquote></div>" 
                )

    def test_multiple_quote_multiple_indent(self):
        md = """
    >   This is a quote


    > with **bold** text
    > across two lines
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
                html,
                "<div><blockquote>This is a quote</blockquote><blockquote>with <b>bold</b> text across two lines</blockquote></div>" 
                )
         
    def test_ul(self):
        md = """
        - first item
        - second item with **bold** text
        - third item
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
                html,
                "<div><ul><li>first item</li><li>second item with <b>bold</b> text</li><li>third item</li></ul></div>"
                )

       
    def test_inline_ul_with_paragraph(self):
        md = "Some intro text\n\n- one\n- two"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
                html,
                "<div><p>Some intro text</p><ul><li>one</li><li>two</li></ul></div>"
                )

    def test_ol(self):
        md = """
        1. first item
        2. second item with **bold** text
        3. third item with `code`
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
                html,
                "<div><ol><li>first item</li><li>second item with <b>bold</b> text</li><li>third item with <code>code</code></li></ol></div>"
                )

    def test_inline_ol_with_paragraph(self):
        md = "Some intro text\n\n1. one\n2. two"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
                html,
                "<div><p>Some intro text</p><ol><li>one</li><li>two</li></ol></div>"
                )

    def test_paragraphs(self):
        md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
