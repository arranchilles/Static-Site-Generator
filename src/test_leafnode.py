import unittest
from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):

    def test_eq(self):

        link = LeafNode("link to the BBC news page", "a", {"href": "https://www.bbc.co.uk/news"})

        self.assertEqual(link.to_html(), '<a href="https://www.bbc.co.uk/news" >link to the BBC news page</a>')
        self.assertEqual(link.children, None)
        self.assertEqual(link.value, "link to the BBC news page")
        self.assertEqual(link.props, {"href": "https://www.bbc.co.uk/news"})

        link = LeafNode("link to the BBC news page", "a")
        
        self.assertEqual(link.props, None)


    def test_raise_error(self):

        with self.assertRaises(ValueError):
        
            LeafNode(None, "a", {"href": "https://www.bbc.co.uk/news"}).to_html()


