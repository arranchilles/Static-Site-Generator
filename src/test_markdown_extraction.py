import unittest
import re
from functions import extract_markdown_images, extract_markdown_links, markdown_to_blocks, block_to_block_type, check_block_is_code, check_block_is_heading, check_block_is_quote, check_block_is_unordered_list, check_block_is_ordered_list, extract_title
from blocktype import BlockType


class TestMarkdownExtraction(unittest.TestCase):
    
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) ![Second Image](https://i.imgur.com/zkllkjjcJKZ.png)"
        )

        self. assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png"), ("Second Image", "https://i.imgur.com/zkllkjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with an [Link](https://www.bbc.co.uk/news)"
        )
        self.assertListEqual([("Link", "https://www.bbc.co.uk/news")], matches)

        matches = extract_markdown_links(
            "[Link](https://www.bbc.co.uk/news)"
        )
        self.assertListEqual([("Link", "https://www.bbc.co.uk/news")], matches)

        matches = extract_markdown_links(
            "![Link](https://www.bbc.co.uk/news)"
        )
        self.assertListEqual([], matches)
        


        matches = extract_markdown_links(
            "This is text with an [Link](https://www.bbc.co.uk/news) and [Iplayer](https://www.bbc.co.uk/iplayer)"
        )

        self. assertListEqual([("Link", "https://www.bbc.co.uk/news"), ("Iplayer", "https://www.bbc.co.uk/iplayer")], matches)

    def test_markdown_to_blocks(self):
        
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""

        blocks = markdown_to_blocks(md)
        print(blocks)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    
    def test_block_to_block_type(self):

        self.assertEqual(block_to_block_type("This is **bolded** paragraph"), BlockType.PARAGRAPH)

        self.assertEqual(block_to_block_type("- This is a list\n- with items"), BlockType.UNORDERED_LIST)

        self.assertEqual(block_to_block_type("1. This is a list\n2. with items"), BlockType.ORDERED_LIST)

        self.assertNotEqual(block_to_block_type("15. This is a list\n2. with items"), BlockType.ORDERED_LIST)

        self.assertEqual(block_to_block_type("> Though shalt not kill\n>Thou shalt not take the lords name in vein"), BlockType.QUOTE)

        self.assertEqual(block_to_block_type("> Though shalt not kill\nThou shalt not take the lords name in vein"), BlockType.PARAGRAPH)

        self.assertEqual(block_to_block_type("# Though shalt not kill"), BlockType.HEADING)
        
        self.assertEqual(block_to_block_type("## Though shalt not kill"), BlockType.HEADING)

        self.assertEqual(block_to_block_type("###### Though shalt not kill"), BlockType.HEADING)

        self.assertEqual(block_to_block_type("####### Though shalt not kill"), BlockType.PARAGRAPH)

        self.assertEqual(block_to_block_type("#######Though shalt not kill"), BlockType.PARAGRAPH)


    def test_extract_title(self):

        self.assertEqual(extract_title("# Though shalt not kill"), "Though shalt not kill")

        with self.assertRaises(ValueError):

            extract_title("Though shalt not kill")

        with self.assertRaises(ValueError):

            extract_title("#Though shalt not kill")

            

