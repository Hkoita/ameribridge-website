import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if privacy policy is already in the footer
    if 'href="privacy-policy.html"' in content:
        continue
    
    # In some files, there is a <div class="footer-legal"> with an existing <a href="#">Privacy Policy</a>
    # Let's replace <a href="#">Privacy Policy</a> with <a href="privacy-policy.html" data-i18n="footer.privacy">Privacy Policy</a>
    content = re.sub(
        r'<a href="#"( style="[^"]*")?>Privacy Policy</a>',
        r'<a href="privacy-policy.html" data-i18n="footer.privacy"\1>Privacy Policy</a>',
        content
    )
    
    # If the file didn't have Privacy Policy but has a footer-legal class, just add it.
    # Wait, the previous grep showed all files had "Privacy Policy".
    # What about artificial-intelligence.html ?
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated footer links.")
