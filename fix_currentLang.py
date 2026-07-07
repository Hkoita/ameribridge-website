with open("js/english-interest-form.js", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace("const currentLang = document.documentElement.lang || 'en';", "")
content = content.replace("e.preventDefault();", "e.preventDefault();\n        const currentLang = document.documentElement.lang || 'en';")

with open("js/english-interest-form.js", "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed currentLang order")
