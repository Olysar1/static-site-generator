import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode()
        node2 = HTMLNode()
        self.assertEqual(node, node2)

    def test_missmatching_tag(self):
        node = HTMLNode('p')
        node2 = HTMLNode('h1')
        self.assertNotEqual(node, node2)

    def test_missmatching_value(self):
        node = HTMLNode('p', 'test_value')
        node2 = HTMLNode('p')
        self.assertNotEqual(node, node2)

    def test_missmatching_children(self):
        node_children = [
            HTMLNode('h1', 'test_children_value1', [], {'font-weight': '700'}),
            HTMLNode('h2', 'test_children_value2', [])
        ]
        node = HTMLNode('p', 'test_value', node_children)
        node2_children = [
            HTMLNode("p", "First paragraph text", [], {"class": "intro"}),
            HTMLNode("a", "Visit Website", [], {"href": "https://example.com", "target": "_blank"}),
            HTMLNode("span", "Highlighted note", [])
        ]
        node2 = HTMLNode('p', 'test_value', node2_children)
        self.assertNotEqual(node, node2)

    def test_missmatching_props(self):
        node = HTMLNode('p', 'test_value', None, {})
        node2 = HTMLNode('p', 'test_value', None, {'href': 'http://example.com'})
        self.assertNotEqual(node, node2)

    def test_props_to_html(self):
        node = HTMLNode(None, None, [], {"href": "https://example.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), ' href="https://example.com" target="_blank"')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "click me!", {"href": "https://example.com", "target": "_blank"})
        self.assertEqual(node.to_html(), '<a href="https://example.com" target="_blank">click me!</a>')

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), '<div><span>child</span></div>')
    
    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

    def test_to_html_multiple_children(self):
        leaf_node = LeafNode("b", "I am iron man")
        empty_parent_node = ParentNode("div", [])
        anchor_with_attributes_node = LeafNode("a", "click for test", {"href": "https://example.com", "target": "_blank"})
        parent_of_three_node = ParentNode("div", [leaf_node, empty_parent_node, anchor_with_attributes_node])
        self.assertEqual(parent_of_three_node.to_html(), '<div><b>I am iron man</b><div></div><a href="https://example.com" target="_blank">click for test</a></div>')

    if __name__ == "__main__":
        unittest.main()

