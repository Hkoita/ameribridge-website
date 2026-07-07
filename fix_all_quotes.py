import re

with open('js/i18n.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
for line in lines:
    match = re.search(r'^(\s*"[^"]+"\s*:\s*")(.*)("\s*,?\s*)$', line)
    if match:
        prefix = match.group(1)
        content = match.group(2)
        suffix = match.group(3)
        # Fix unescaped quotes in content
        # Note: some might already be escaped like \"
        # so let's unescape all then escape all
        content = content.replace('\\"', '"').replace('"', '\\"')
        new_lines.append(prefix + content + suffix + '\n')
    else:
        new_lines.append(line)

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

