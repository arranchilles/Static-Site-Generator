import re
from textnode import TextType, TextNode
from htmlnode import HTMLNode
from leafnode import LeafNode
from blocktype import BlockType
from parentnode import ParentNode

def text_node_to_html(text_node):
    
    type = text_node.text_type
    
    match type:

        case TextType.TEXT:
            
            return LeafNode(text_node.text) 
        case TextType.BOLD:

            return LeafNode(text_node.text, "b")
        case TextType.ITALIC:
            
            return LeafNode(text_node.text, "i")
        case TextType.CODE:

            return LeafNode(text_node.text, "code")
        case TextType.LINK:
            
            return LeafNode(text_node.text, "a", {"href": text_node.url})
        case TextType.IMAGE:
            
            return LeafNode("", "img", {"src": text_node.url, "alt": text_node.text})
        
    raise ValueError(f"TextNode type is and invalid TextType Enmum value {type}")


def split_nodes_delimiter(old_nodes, delimiter, text_type):
   
    new_nodes = list()

    if text_type not in TextType:

        raise ValueError("Invalid text_type value, must be a property of TextType")

    for node in old_nodes:
        
        if not isinstance(node, TextNode):
          
            raise ValueError("Old node in split_nodes_delimiter function must be of type TextNode")

        if node.text_type != TextType.TEXT:
            
            new_nodes.append(node)
            continue

        text_strings = node.text.split(delimiter)
        node_parts = list()
        if len(text_strings) % 2 == 0:

            raise Exception("The delimiter character needs to appear in pairs to be valid. Either no opening or closing delimiter")
        
        for i in range(0, len(text_strings)):
           
            if len(text_strings[i]) == 0:
                continue

            if i % 2 == 0:
                node_parts.append(TextNode(text_strings[i], TextType.TEXT))
                continue
            else: 
                node_parts.append(TextNode(text_strings[i], text_type))

        new_nodes.extend(node_parts)
    return new_nodes

def extract_markdown_images(text):

    list_of_alt_text_and_src_tupples = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return list_of_alt_text_and_src_tupples

def extract_markdown_links(text):

    list_of_anchor_text_and_hrefs_tupples = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    return list_of_anchor_text_and_hrefs_tupples

def split_nodes_image(old_nodes):

    new_nodes = list()

    for node in old_nodes:

        if node.text_type != TextType.TEXT:

            new_nodes.append(node)
            continue

        text = node.text
        image_tupples = extract_markdown_images(text)

        if len(image_tupples) == 0:
        
            new_nodes.append(TextNode(text, TextType.TEXT))
            continue

        image_strings = list()

        for image in image_tupples:
            image_strings.append(f"![{image[0]}]({image[1]})")


        index = 0
        for image in image_strings:

            fragements = text.split(image, 1)
            
            if(fragements[0]):

                new_nodes.append(TextNode(fragements[0], TextType.TEXT))

            new_nodes.append(TextNode(image_tupples[index][0], TextType.IMAGE, image_tupples[index][1]))

            if(fragements[1]):
                text = fragements[1]

            index +=1

        if fragements and fragements[1]:
            new_nodes.append(TextNode(fragements[1], TextType.TEXT))
            
    return new_nodes

            
def split_nodes_link(old_nodes):

    new_nodes = list()

    for node in old_nodes:
        
        if node.text_type != TextType.TEXT:

            new_nodes.append(node)
            continue

        text = node.text
        image_tupples = extract_markdown_links(text)

        if len(image_tupples) == 0:
        
            new_nodes.append(TextNode(text, TextType.TEXT))
            continue

        image_strings = list()

        for image in image_tupples:
            image_strings.append(f"[{image[0]}]({image[1]})")


        index = 0
        for image in image_strings:

            fragements = text.split(image, 1)
            
            if(fragements[0]):

                new_nodes.append(TextNode(fragements[0], TextType.TEXT))

            new_nodes.append(TextNode(image_tupples[index][0], TextType.LINK, image_tupples[index][1]))

            if(fragements[1]):
                text = fragements[1]

            index +=1
         
        if fragements and fragements[1]:
            new_nodes.append(TextNode(fragements[1], TextType.TEXT))
   
    return new_nodes


def text_to_textnodes(text):

    nodes = [TextNode(text, TextType.TEXT)]

    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)

    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)

    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

    nodes = split_nodes_image(nodes)
 
    nodes = split_nodes_link(nodes)

    return nodes

def markdown_to_blocks(markdown_document):

    blocks = markdown_document.split("\n\n")

    for i in range(len(blocks)):
        
        blocks[i] = blocks[i].strip()

    filtered_blocks = list()

    for block in blocks:

        if isinstance(block, str) and len(block) > 0:
            filtered_blocks.append(block)

    return filtered_blocks
        
def block_to_block_type(block):

    if check_block_is_heading(block):

        return BlockType.HEADING
    
    if check_block_is_code(block):

        return BlockType.CODE

    if check_block_is_quote(block):

        return BlockType.QUOTE

    if check_block_is_unordered_list(block):

        return BlockType.UNORDERED_LIST
    
    if check_block_is_ordered_list(block):

        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def check_block_is_heading(block):

    heading_regex = "^#{1,6} .*"
    
    if(re.search(heading_regex, block)):

        return True

    return False

def check_block_is_code(block):

    code_block_regex = r"`{3}[\s\S]*?`{3}"
    if(re.search(code_block_regex, block)):

        return True

    return False

def check_block_is_quote(block):

    quote_block_regex = "^>.*"

    lines = block.split("\n")

    for line in lines:

        if re.search(quote_block_regex, line):
            continue
        
        return False

    return True


def check_block_is_unordered_list(block):

    unordered_list_regex = "^- .*"
    
    lines = block.split("\n")

    for line in lines:

        if re.search(unordered_list_regex, line):

            continue

        return False

    return True

def check_block_is_ordered_list(block):

    ordered_list_regex = r"^\d+\. "
    
    lines = block.split("\n")
    number = 1

    for line in lines:

        if re.search(ordered_list_regex, line):

            num_match = re.search(r"^\d+", line).group()

            if(number == int(num_match)):
                number +=1 
                continue

        return False

    return True


def markdown_to_html_node(markdown_document):

    blocks = markdown_to_blocks(markdown_document)
    children = list()

    for block in blocks:
        htmlnode = block_to_html(block)
        children.append(htmlnode)
       
    return ParentNode("div", children, None)
       
def block_to_html(markdown_block):

    block_type = block_to_block_type(markdown_block)

    if block_type == BlockType.HEADING:
        
        return create_heading_html_from_block(markdown_block)

    if block_type == BlockType.CODE:
        
        return create_code_html_from_block(markdown_block)

    if block_type == BlockType.QUOTE:

        return create_quote_html_from_block(markdown_block)

    if block_type == BlockType.UNORDERED_LIST:
        
        return create_unordered_list_html_from_block(markdown_block)

    if block_type == BlockType.ORDERED_LIST:

        return create_ordered_list_html_from_block(markdown_block)

    if block_type == BlockType.PARAGRAPH:

        return create_paragraph_from_block(markdown_block)

    raise ValueError("Invalid block type argument in block_to_html.")


def text_to_children(text):

    text_nodes = text_to_textnodes(text)
    children = []
    for text_node in text_nodes:
        html_node = text_node_to_html(text_node)
        children.append(html_node)
    return children



def create_heading_html_from_block(block):

    header_regex = r"^#+"
    hashes = re.search(header_regex, block).group()
    header_level = hashes.count("#")
    header_content = block.lstrip("#").lstrip()
    children = text_to_children(header_content)
    return ParentNode(f"h{header_level}", children)


def create_code_html_from_block(block):

    if not block.startswith("```") or not block.endswith("```"):
        raise ValueError("invalid code block")
    text = block[4:-3]
    raw_text_node = TextNode(text, TextType.TEXT)
    child = text_node_to_html(raw_text_node)
    code = ParentNode("code", [child])
    return ParentNode("pre", [code])


def create_quote_html_from_block(block):
        
    lines = block.split("\n")
    new_lines = []

    for line in lines:
        if not line.startswith(">"):
            raise ValueError("invalid quote block")

        new_lines.append(line.lstrip(">").strip())

    content = " ".join(new_lines)
    children = text_to_children(content)
    return ParentNode("blockquote", children)


def create_unordered_list_html_from_block(block):

    lines = block.split("- ")

    list_items = list()
   
    for line in lines:

        if len(line) < 1:
            continue

        line = line.strip()
        children = text_to_children(line)
        list_items.append(ParentNode("li", children))

    parent_node = ParentNode("ul", list_items)

    return parent_node


def create_ordered_list_html_from_block(block):

    lines = block.split("\n")

    pattern = r"\d+\. "

    list_items = list()

    for line in lines:
        line = line.strip()
        list_item_content = re.split(pattern, line)[1]
        children = text_to_children(list_item_content)
        list_items.append(ParentNode("li", children))

    parent_node = ParentNode("ol", list_items)

    return parent_node

def create_paragraph_from_block(block):

    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)


def extract_title(markdown):

    title_regex = r"^# .+$"
    title_markdown = re.search(title_regex, markdown, flags=re.MULTILINE)
    if not title_markdown:

        raise ValueError("No h1 Title supplied to makrdown needs # title_content")
    
    title_markdown = title_markdown.group()
    if not title_markdown or len(title_markdown) <= 0:

        raise ValueError("No h1 Title supplied to makrdown needs # title_content")

    header_content = title_markdown.lstrip("# ").lstrip()
    return header_content 
