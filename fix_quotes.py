import re

with open('js/i18n.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix mailto links in i18n
content = content.replace(
    '<a href="mailto:contact@ameribridge-univ.org" style="color: var(--ab-teal); text-decoration: underline;">',
    '<a href=\\"mailto:contact@ameribridge-univ.org\\" style=\\"color: var(--ab-teal); text-decoration: underline;\\">'
)

# Fix privacy policy link in terms
content = content.replace(
    '<a href="privacy-policy.html" style="color: var(--ab-teal); text-decoration: underline;">',
    '<a href=\\"privacy-policy.html\\" style=\\"color: var(--ab-teal); text-decoration: underline;\\">'
)

# Fix double commas again just in case
content = content.replace('},,', '},')

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(content)
