import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):

    def test_eq(self):
        
        node1 = HTMLNode("p", "That cat attacked the dog", None, {"style":"color:red;background-color:black"})
        node2 = HTMLNode("p", "That cat attacked the dog", None, {"style":"color:red;background-color:black"})
        
        self.assertEqual(node1, node2, 'Two identical nodes')
        self.assertEqual(node1.tag, "p")
        self.assertEqual(node1.value, "That cat attacked the dog")
        self.assertEqual(node1.children, None)
        self.assertEqual(node1.props, {"style":"color:red;background-color:black"})


        node1 = HTMLNode("p", "That cat attacked the dog")
        node2 = HTMLNode("p", "That cat attacked the dog") 

        self.assertEqual(node1, node2, "Checking None params in children and props")
        
        node1 = HTMLNode("p")
        node2 = HTMLNode("p") 

        self.assertEqual(node1, node2, "Checking Only Elements as values") 


    def test_not_eq(self):

        node1 = HTMLNode("p", "That cat attacked the dog", None, {"style":"color:red;background-color:red"})
        node2 = HTMLNode("p", "That cat attacked the dog", None, {"style":"color:red;background-color:black"})
        
        self.assertNotEqual(node1, node2, 'Test different properties')
        
        node1 = HTMLNode("div", "That cat attacked the dog", None, {"style":"color:red;background-color:black"})
        node2 = HTMLNode("p", "That cat attacked the dog", None, {"style":"color:red;background-color:black"})
        
        self.assertNotEqual(node1, node2, 'Test different elements')
    

    def test_raise_error(self):
  
        node1 = HTMLNode("div", "That cat attacked the dog", None, {"style":"color:red;background-color:black"})
        with self.assertRaises(NotImplementedError):
            node1.to_html()
