import os
import glob
import re

def remove_http_backend(html_path):
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The string to remove
    target = '<script src="https://unpkg.com/i18next-http-backend@2.5.0/i18nextHttpBackend.min.js"></script>\n'
    target2 = '<script src="https://unpkg.com/i18next-http-backend@2.5.0/i18nextHttpBackend.min.js"></script>'
    
    modified = False
    if target in content:
        content = content.replace(target, '')
        modified = True
    elif target2 in content:
        content = content.replace(target2, '')
        modified = True
        
    if modified:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Removed i18nextHttpBackend from {html_path}")

def main():
    directory = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/"
    for file_path in glob.glob(os.path.join(directory, "*.html")):
        remove_http_backend(file_path)

if __name__ == '__main__':
    main()
