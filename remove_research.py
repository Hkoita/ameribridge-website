import os
import glob
import re

def remove_research_link():
    directory = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/"
    
    # 1. Process HTML files
    html_files = glob.glob(os.path.join(directory, "*.html"))
    # Regex to match the research nav item exactly, handling any href and any whitespace
    nav_pattern = re.compile(r'\s*<li class="nav-item">\s*<a href="[^"]*" class="nav-link" data-i18n="nav\.research">Research</a>\s*</li>')
    
    for filepath in html_files:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        new_content = nav_pattern.sub('', content)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Removed research link from {os.path.basename(filepath)}")

    # 2. Process js/i18n.js
    i18n_path = os.path.join(directory, "js", "i18n.js")
    if os.path.exists(i18n_path):
        with open(i18n_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # We look for the exact lines in the translation dictionary and remove them
        # Note: the comma might be at the end, but the next item might not need it if it was the last.
        # "research": "Research", 
        # "research": "Recherche",
        # Actually it's followed by "contact": "Contact" in our previous i18n object.
        # So we can just remove: `"research": "Research",\n            `
        # Let's just use regex.
        new_content = re.sub(r'\s*"research":\s*"Research",', '', content)
        new_content = re.sub(r'\s*"research":\s*"Recherche",', '', new_content)
        
        if new_content != content:
            with open(i18n_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print("Removed research keys from i18n.js")

if __name__ == "__main__":
    remove_research_link()
    print("Process complete.")
