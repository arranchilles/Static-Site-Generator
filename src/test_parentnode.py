import unittest
from parentnode import ParentNode
from leafnode import LeafNode

class TestParentNode(unittest.TestCase):

    maxDiff = None
    
    def test_to_html_with_children(self):
    
        child_node = LeafNode("child", "span")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
    
        grandchild_node = LeafNode("grandchild", "b")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

        greatgrandchild_node = LeafNode("BBC News", "h2", {"style":"color:yellow;"}) 
        second_grandchild_node = LeafNode("The BBC is a reliable source of news. Be carefull wiht govement related topics and left wing bias", "p")
        first_grandchild_node = ParentNode("a", [greatgrandchild_node], {"href":"https://www.bbc.co.uk/news"}) 
        parentnode = ParentNode("div", [first_grandchild_node, second_grandchild_node])

        self.assertEqual(
            parentnode.to_html(),
            '<div><a href="https://www.bbc.co.uk/news" ><h2 style="color:yellow;" >BBC News</h2></a><p>The BBC is a reliable source of news. Be carefull wiht govement related topics and left wing bias</p></div>'
        )

        
    def test_raise_error(self):

        with self.assertRaises(ValueError):
        
            ParentNode("a", "", {"href": "https://www.bbc.co.uk/news"}).to_html()


