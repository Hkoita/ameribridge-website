with open('js/i18n.js', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('},,', '},')

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(content)

