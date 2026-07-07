with open("js/english-interest-form.js", "r", encoding="utf-8") as f:
    content = f.read()

# Update success messages
content = content.replace(
    'const msgEn = "Your request for the English Program — September 2026 has been received. The AmeriBridge team will contact you using the information provided.";',
    'const msgEn = "Your request for the AmeriBridge English Program — September 2026 has been received. Our team will review your information and contact you by email, phone or WhatsApp with the next steps.";'
)

content = content.replace(
    'const msgFr = "Votre demande concernant le programme d’anglais de septembre 2026 a bien été reçue. L’équipe AmeriBridge vous contactera à l’aide des informations fournies.";',
    'const msgFr = "Votre demande concernant le programme d’anglais AmeriBridge de septembre 2026 a bien été reçue. Notre équipe examinera vos informations et vous contactera par email, téléphone ou WhatsApp pour vous communiquer les prochaines étapes.";'
)

content = content.replace(
    'const errEn = "We could not submit your request. Please try again or contact us at <a href=\'mailto:contact@ameribridge-univ.org\'>contact@ameribridge-univ.org</a>.";',
    'const errEn = "We could not submit your request. Please try again. If the problem continues, contact us at <a href=\'mailto:contact@ameribridge-univ.org\'>contact@ameribridge-univ.org</a>.";'
)

content = content.replace(
    'const errFr = "Votre demande n’a pas pu être envoyée. Veuillez réessayer ou nous contacter à l’adresse <a href=\'mailto:contact@ameribridge-univ.org\'>contact@ameribridge-univ.org</a>.";',
    'const errFr = "Votre demande n’a pas pu être envoyée. Veuillez réessayer. Si le problème persiste, contactez-nous à l’adresse <a href=\'mailto:contact@ameribridge-univ.org\'>contact@ameribridge-univ.org</a>.";'
)

with open("js/english-interest-form.js", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated js/english-interest-form.js")
