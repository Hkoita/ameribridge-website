import re

with open("js/i18n.js", "r", encoding="utf-8") as f:
    content = f.read()

# Update English Privacy
old_en = '"privacy": "Your information will only be used to respond to your request and provide information about the AmeriBridge English Program."'
new_en = '"privacy": "Your information will only be used to respond to your request, communicate about the program and organize next steps. <a href=\\"privacy-policy.html\\" style=\\"color: var(--ab-navy); text-decoration: underline;\\">Privacy Policy</a>"'
content = content.replace(old_en, new_en)

# Update French Privacy
old_fr = '"privacy": "Vos informations seront uniquement utilisées pour répondre à votre demande et fournir des informations sur le programme d’anglais AmeriBridge."'
new_fr = '"privacy": "Vos informations seront uniquement utilisées pour répondre à votre demande, communiquer au sujet du programme et organiser les prochaines étapes. <a href=\\"privacy-policy.html\\" style=\\"color: var(--ab-navy); text-decoration: underline;\\">Politique de confidentialité</a>"'
content = content.replace(old_fr, new_fr)

with open("js/i18n.js", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated i18n.js privacy strings")
