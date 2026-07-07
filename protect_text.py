import glob

html_files = glob.glob("*.html")

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Protect AmeriBridge University
    content = content.replace('AmeriBridge University', '<span translate="no">AmeriBridge University</span>')
    content = content.replace('<span translate="no"><span translate="no">AmeriBridge University</span></span>', '<span translate="no">AmeriBridge University</span>')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Text protected.")
