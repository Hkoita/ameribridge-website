import re

with open('js/i18n.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove the terms link from the English footer
content = re.sub(
    r',\s*"terms":\s*"Terms of Use"',
    '',
    content
)

# 2. Remove the terms link from the French footer
content = re.sub(
    r',\s*"terms":\s*"Conditions d\'utilisation"',
    '',
    content
)

# 3. Remove the terms object from both en and fr.
# We match ',\s*"terms": {' and everything up to the corresponding closing brace before '}' or ending of the object.
# To be safe, since "terms": { ends with '    "back": "Retour à l\'accueil"\n          }' or similar.
# Let's use a non-greedy regex that ends with 'back": "[^"]*"\n          }'
content = re.sub(
    r',\s*"terms":\s*\{[\s\S]*?"back":\s*"[^"]*"\n\s*\}',
    '',
    content
)

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Removed terms from i18n.js")

