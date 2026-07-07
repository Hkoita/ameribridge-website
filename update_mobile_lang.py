import os
import glob

def update_mobile_btn(html_path):
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()

    target = 'class="nav-link">Language: EN / FR</a>'
    replacement = 'class="nav-link lang-switch">Language: EN / FR</a>'
    
    if target in content:
        content = content.replace(target, replacement)
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated mobile button in {html_path}")

def main():
    directory = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/"
    for file_path in glob.glob(os.path.join(directory, "*.html")):
        update_mobile_btn(file_path)

if __name__ == '__main__':
    main()
