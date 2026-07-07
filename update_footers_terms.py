import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'href="terms-of-use.html"' in content:
        continue
    
    # We want to add terms-of-use next to privacy-policy.html in the footer-legal div.
    # Look for: <a href="privacy-policy.html" data-i18n="footer.privacy">Privacy Policy</a>
    # or similar.
    # Let's replace the Privacy Policy link with BOTH links.
    
    replacement = r'<a href="privacy-policy.html" data-i18n="footer.privacy"\1>Privacy Policy</a>\n                    <a href="terms-of-use.html" data-i18n="footer.terms" style="color: rgba(255,255,255,0.4); text-decoration: none;">Terms of Use</a>'
    
    content = re.sub(
        r'<a href="privacy-policy.html" data-i18n="footer.privacy"([^>]*)>Privacy Policy</a>',
        replacement,
        content
    )
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated footers with Terms of Use link.")
