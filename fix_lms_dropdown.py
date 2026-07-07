import os
import glob
import re

for filepath in glob.glob("*.html"):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Match the <li class="nav-item"> ... </li> for LMS Platform
    # It might have class="nav-link" or class="nav-link active"
    # We want to replace the whole <li> with a simple <li> containing only the <a> without the chevron
    
    pattern = r'<li class="nav-item">\s*<a href="([^"]+)" class="([^"]+)" data-i18n="nav.lmsPlatform">LMS Platform\s*<i class="fas fa-chevron-down"></i></a>\s*<div class="dropdown">.*?</div>\s*</li>'
    
    # We replace it with:
    # <li class="nav-item"><a href="\1" class="\2" data-i18n="nav.lmsPlatform">LMS Platform</a></li>
    
    def repl(m):
        href = m.group(1)
        classes = m.group(2)
        # remove 'active' from dropdown if we want? The user said keep formatting.
        return f'<li class="nav-item"><a href="{href}" class="{classes}" data-i18n="nav.lmsPlatform">LMS Platform</a></li>'
    
    new_content, count = re.subn(pattern, repl, content, flags=re.DOTALL)
    
    if count > 0:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated {filepath}")
