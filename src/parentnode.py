from htmlnode import HTMLNode

class ParentNode(HTMLNode):

    def __init__(self, tag, children, props = None ):

        super().__init__(tag, None, children, props)


    def to_html(self):

        if not self.tag:

            raise ValueError("A ParentNode must have a tag.")

        if not self.children:

            raise ValueError("How can a ParentNode have no children THINK!")

        html_start_tag = f'<{self.tag}';

        if self.props:

            html_start_tag += " " + self.props_to_html() + " "

        html_start_tag += ">"

        html_end_tag = f'</{self.tag}>'
        node_value = ""       

        for tag in self.children:
            
            node_value += tag.to_html()

        return html_start_tag + node_value + html_end_tag



