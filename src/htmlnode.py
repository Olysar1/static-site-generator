class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict[str, str] | None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Subclass must implement this method")
    
    def props_to_html(self):
        if not self.props:
            return ''
        
        result = ''

        for key, value in self.props.items():
            result += f' {key}="{value}"'

        return result

    def __eq__(self, other: "HTMLNode"):
        return (
            self.tag == other.tag
            and self.value == other.value
            and self.children == other.children
            and self.props == other.props
        ) 

    def __repr__(self):
        return f"HTML(tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict[str, str] | None = None):
        super().__init__(tag = tag, value = value, children = None, props = props)

    def to_html(self):
        if self.value == None and self.tag != "img":
            raise ValueError("'value' is required")
        if self.tag == None:
            return self.value
        if self.tag == "img":
            return f"<{self.tag}{self.props_to_html()} />"

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"HTML(tag: {self.tag}, value: {self.value}, props: {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list["HTMLNode"], props: dict[str, str] | None = None):
        super().__init__(tag = tag, value = None, children = children, props = props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("'tag' is required")
        if self.children == None:
            raise ValueError("'children' is required for the parent node")

        children_html = ""

        for node in self.children:
            children_html += node.to_html()

        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
