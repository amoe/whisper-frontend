import os
import sys
import mimetypes

base_dir = sys.argv[1]
lang = sys.argv[2]

for root, dirs, files in os.walk(base_dir):
    relative_root = os.path.relpath(root, base_dir)
    for file_ in files:
        absolute_path = os.path.join(root, file_)
        type_, encoding = mimetypes.guess_type(absolute_path)

        if type_ and type_.startswith('video/'):
            print(absolute_path)
            
        
