from htmlnode import HTMLNode

class LeafNode(HTMLNode): 

    def __init__(self, value = None, tag = None, props = None):
        
        if value is None:

            raise ValueError(f"LeafNode must have value {value} has no value")

        super().__init__(tag, value, None, props)


    def to_html(self):
        
        if self.value is None:

            raise ValueError("LeafNode must have value")

        if self.tag is None:

            return self.value
        
        html_start_tag = f'<{self.tag}' 

        if self.props_to_html():
            
            html_start_tag += " " + self.props_to_html() + " "
        
        html_start_tag += ">"

        html_end_tag = f'</{self.tag}>'
        return html_start_tag + self.value + html_end_tag
