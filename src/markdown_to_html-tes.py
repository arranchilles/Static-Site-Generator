import unittest
from functions import create_heading_html_from_block, create_code_html_from_block, create_quote_html_from_block, create_unordered_list_html_from_block, create_ordered_list_html_from_block, create_unordered_list_html_from_block, create_paragraph_from_code_block
from functions import block_to_html
from blocktype import BlockType
from parentnode import ParentNode
from htmlnode import HTMLNode


class TestMarkdownToHtml(unittest.TestCase):

    
    def test_markdown_to_header(self):
        
        header_markdown = "#### sub header level 4"
        self.assertEqual( create_heading_html_from_block(header_markdown), HTMLNode("h4", "sub header level 4"))

        header_markdown = "# header level 1"
        self.assertEqual(create_heading_html_from_block(header_markdown), HTMLNode("h1", "header level 1"))


    def test_markdown_to_code_html(self):
        
        code_markdown = "```function your_mum(input);console.log(\"cheese\")```"
        control =  ParentNode("pre", [HTMLNode("code", "function your_mum(input);console.log(\"cheese\")")])
        test_case = create_code_html_from_block(code_markdown)
        #print(test_case.children, "<---test_case", control.children)
        self.assertEqual(test_case, control)

        
    def test_markdown_to_quote_html(self):

        quote_markdown = "> Though shalt not kill\n>Thou shalt not take the lords name in vein"
        self.assertEqual(create_quote_html_from_block(quote_markdown), HTMLNode("blockquote", " Though shalt not kill\nThou shalt not take the lords name in vein"))

    def test_create_unordered_list_html_from_block(self):

        control = ParentNode("ul", [HTMLNode("li", "This is a list"), HTMLNode("li", "with items")])
        test_case = create_unordered_list_html_from_block("- This is a list\n- with items")
        print(test_case.children, "<---test_case", control.children)

        self.assertEqual(test_case,  control) 


    def test_create_ordered_list_html_from_block(self):
        control = ParentNode("ol", [HTMLNode("li", "This is a list"), HTMLNode("li", "with items")])
        test_case = create_ordered_list_html_from_block("1. This is a list\n2. with items")
        print(test_case, "<---test_case", control)
        self.assertEqual(test_case, control) 


    def test_create_paragraph_from_code_block(self):

        self.assertEqual(create_paragraph_from_code_block("1. This is a list\n2. with items"),  HTMLNode("p", "1. This is a list\n2. with items"))


    def test_block_to_html(self):

        header_markdown = "#### sub header level 4"

        self.assertEqual(block_to_html(header_markdown), HTMLNode("h4", "sub header level 4"))

        

 
