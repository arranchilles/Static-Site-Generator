import sys 
from textnode import TextNode 
from fs_functions import directory_builder
from site_generation import generate_page, generate_page_recursive

def main():
    if len(sys.argv) > 2:
        raise ValueError(f"The file needs the basepath argument, {len(sys.argv) - 1} arguments given")

    if len(sys.argv) == 1:
        basepath = "/"
    else:
        basepath = sys.argv[1]

    print(basepath)
    directory_builder("static/", "docs/")
    generate_page_recursive("content", "template.html", "docs", basepath)

if __name__ == "__main__":
    main()

