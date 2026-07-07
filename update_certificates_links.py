import os
import glob
import re

files_to_check = glob.glob("**/*.html", recursive=True) + glob.glob("**/*.js", recursive=True)

modified_files = []

for file_path in files_to_check:
    if "node_modules" in file_path or ".gemini" in file_path or ".git" in file_path:
        continue
        
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except:
        continue

    original_content = content
    
    # Replace id="certificates"
    content = content.replace('id="certificates"', 'id="courses-professional-certificates"')
    
    # Replace href="#certificates"
    content = content.replace('href="#certificates"', 'href="#courses-professional-certificates"')
    
    # Replace programs.html#certificates
    content = content.replace('programs.html#certificates', 'programs.html#courses-professional-certificates')
    
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        modified_files.append(file_path)

print("Modified files:")
for f in modified_files:
    print(f)
