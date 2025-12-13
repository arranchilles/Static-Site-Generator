from textnode import TextNode 
from fs_functions import directory_builder
from site_generation import generate_page, generate_page_recursive

directory_builder("static/", "public/")
generate_page_recursive("content", "template.html", "public")

