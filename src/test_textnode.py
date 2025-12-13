import unittest
from textnode import TextNode, TextType 
from functions import text_node_to_html, split_nodes_delimiter, split_nodes_image, split_nodes_link, text_to_textnodes

class TestTextNode(unittest.TestCase):

    def test_eq(self):
        
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
        
        self.assertEqual(node.text, "This is a text node")
        self.assertEqual(node.text_type, TextType.BOLD)
        self.assertEqual(node.url, None)


        node = TextNode("This is a text node", TextType.BOLD, "https://bbc.co.uk/news")
        node2 = TextNode("This is a text node", TextType.BOLD, "https://bbc.co.uk/news")
        self.assertEqual(node, node2)
        self.assertEqual(node.url, "https://bbc.co.uk/news")

    def test_not_eq(self):
       
        node1 = TextNode("This is the primary node", TextType.ITALIC)
        node2 = TextNode("This is the secondary node", TextType.ITALIC)
        self.assertNotEqual(node1, node2)
        
        node1 = TextNode("This is the primary node", TextType.BOLD)
        node2 = TextNode("This is the primary node", TextType.ITALIC)
        self.assertNotEqual(node1, node2)

class TestTextNodeToHTMLNode(unittest.TestCase):


    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")


    def test_image(self):
        node = TextNode("This is an image", TextType.IMAGE, "https://www.boot.dev")
        html_node = text_node_to_html(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "https://www.boot.dev", "alt": "This is an image"},
        )

def test_bold(self):
        node = TextNode("This is bold", TextType.BOLD)
        html_node = text_node_to_html(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is bold")

class TestSplitNodesDelimiter(unittest.TestCase):
    
    def test_bold(self):
        
        nodes = [
            TextNode("**This** is just a **bold** bit of **text** marked by double * brackets", TextType.TEXT),
        ]

        self.assertEqual(split_nodes_delimiter(nodes, "**", TextType.BOLD), [TextNode("This", TextType.BOLD), 
                                                                             TextNode(" is just a ", TextType.TEXT), 
                                                                             TextNode("bold", TextType.BOLD), 
                                                                             TextNode(" bit of ", TextType.TEXT),
                                                                             TextNode("text", TextType.BOLD), 
                                                                             TextNode(" marked by double * brackets", TextType.TEXT) 
                                                                             ])


class TestSplitNodesImage(unittest.TestCase):

    def test_single_image(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

class TestSplitNodesLink(unittest.TestCase):

    def test_single_link(self):
        node = TextNode(
            "This is text with an [image](https://i.imgur.com/zjjcJKZ.png) and another [second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.LINK, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

class TestSplitNodesMix(unittest.TestCase):

        
    maxDiff = None

    def test_text_to_textnodes(self):
        

        nodes = text_to_textnodes(
            "This is **text** with an _italic_ word and a `code block` and an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://boot.dev)"
        )
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            nodes,
        )


if __name__ == "__main__":
    unittest.main()
