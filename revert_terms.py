import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

# Remove the Terms of Use link from the footer
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We look for the exact string added by the previous script:
    # \n                    <a href="terms-of-use.html" data-i18n="footer.terms" style="color: rgba(255,255,255,0.4); text-decoration: none;">Terms of Use</a>
    # or similar.
    content = re.sub(
        r'\n\s*<a href="terms-of-use.html"[^>]*>Terms of Use</a>',
        '',
        content
    )
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Removed terms-of-use links from all HTML files.")

# Also remove terms-of-use.html
if os.path.exists('terms-of-use.html'):
    os.remove('terms-of-use.html')
    print("Deleted terms-of-use.html")

