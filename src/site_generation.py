import os
from functions import extract_title, markdown_to_html_node

def generate_page(from_path, template_path, dest_path, basepath):

    print(f"Generating page from {from_path} to {dest_path} using {template_path}.")

    if not os.path.isfile(from_path):

        raise FileNotFound(f"The path {from_path} does not lead to a markdown file")

    if not os.path.isfile(template_path):

        raise FileNotFound(f"The path {template_path} does not lead to a template file file")
    
    markdown_file = open(from_path)
    markdown = markdown_file.read()
    markdown_file.close()

    template_file = open(template_path)
    template = template_file.read()
    template_file.close()

    page_html_node = markdown_to_html_node(markdown)
    page_html = page_html_node.to_html()

    title_text = extract_title(markdown)
    template =  template.replace("{{ Title }}", title_text)

    template = template.replace("{{ Content }}", page_html)
    template = template.replace(f"href=\"/", f"href=\"{basepath}")
    template = template.replace(f"src=\"/", f"src=\"{basepath}")
    
    directories = dest_path.split("/")[0:-1]
    
    path = "./"
    for dir in directories:
        path = os.path.join(path, dir)

        if not os.path.isdir(path):

            os.mkdir(path)
   
    html_file = open(dest_path, "w")
    html_file.write(template)
    html_file.close()



def generate_page_recursive(dir_path_content, template_path, dest_dir_path, basepath):

    if not os.path.isdir(dir_path_content):

        raise FileNotFoundError(f"{dir_path_content} does not lead to a directory")


    nodes = os.listdir(dir_path_content)
    
    directories = list()

    for node in nodes:

        source_node_path = os.path.join(dir_path_content, node)
        node_dest_path = os.path.join(dest_dir_path, node)

        if os.path.isfile(source_node_path): 
            node_dest_path = node_dest_path.rstrip("md") + "html"
            generate_page(source_node_path, template_path, node_dest_path, basepath)
            
        else:
            os.mkdir(node_dest_path)
            generate_page_recursive(source_node_path, template_path, node_dest_path, basepath)
