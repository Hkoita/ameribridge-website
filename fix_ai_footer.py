import re

with open('artificial-intelligence.html', 'r', encoding='utf-8') as f:
    content = f.read()

replacement = """<div class="footer-bottom" style="border-top: 1px solid rgba(255,255,255,0.05); padding: 40px 0; text-align: center; color: rgba(255,255,255,0.4); display: flex; flex-direction: column; align-items: center; gap: 15px;">
                <p>&copy; 2027 AmeriBridge University. All rights reserved.</p>
                <div class="footer-legal" style="display: flex; gap: 20px; font-size: 0.9rem;">
                    <a href="privacy-policy.html" data-i18n="footer.privacy" style="color: rgba(255,255,255,0.4); text-decoration: none;">Privacy Policy</a>
                </div>
            </div>"""

content = re.sub(r'<div class="footer-bottom"[^>]*>[\s\S]*?<p>&copy; 2024 AmeriBridge University. All rights reserved.</p>\s*</div>', replacement, content)

with open('artificial-intelligence.html', 'w', encoding='utf-8') as f:
    f.write(content)

