import os
import shutil
def directory_builder(source_dir, public_dir):

    if not os.path.exists(source_dir):

        raise FileNotFoundError(f"The source_dir is an invalid dir path {source_dir} given")

    if not os.path.exists(public_dir):

        raise FileNotFoundError(f"The source_dir is an invalid dir path {public_dir} given")

    shutil.rmtree(public_dir)
    os.mkdir(public_dir)
    directory_nodes = os.listdir(source_dir)

    files = list()
    dirs = list()

    for node in directory_nodes:
        
        node_path = os.path.join(source_dir,  node)

        if os.path.isfile(node_path):
            
            file_dest = os.path.join(public_dir, node) 
            shutil.copy(node_path, file_dest)
            files.append(node_path)

        else:

            dirs.append(node)

    for dir in dirs:
        
        new_dir = os.path.join(public_dir, dir) 
        child_src_dir = os.path.join(source_dir, dir)
        os.mkdir(new_dir)
        directory_builder(child_src_dir, new_dir)

    return
