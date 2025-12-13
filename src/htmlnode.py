class HTMLNode:

    
    def __init__(self, tag = None, value = None, children= None, props = None):
        
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    
    def to_html(self):
        
        raise NotImplementedError

  
    def props_to_html(self):
        
        if not self.props:

            return ""

        attribute_string = ""

        for key,value in self.props.items():
            
            attribute_string += f"{key}=\"{value}\" "
            
        attribute_string = attribute_string.rstrip(" ")
        return attribute_string

    
    def __eq__(self, html_node):
        
        if self.tag != html_node.tag:

            return False
        
        if self.value != html_node.value:
            
            return False
        
        if self.children != html_node.children:
            
            return False

        if self.props != html_node.props:
            
            return False
        
        return True
   

    def __repr__(self):

        if self.children:

            childText = f"has-children" 

        else: 

            childText = "No-Children"

        return f"<{self.tag} {self.props_to_html()}>{self.value} {childText}</{self.tag}>"
