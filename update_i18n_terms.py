import re

with open('js/i18n.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Add to English footer translation
content = re.sub(
    r'("privacy":\s*"Privacy Policy")',
    r'\1,\n            "terms": "Terms of Use"',
    content
)

# Add to French footer translation
content = re.sub(
    r'("privacy":\s*"Politique de confidentialité")',
    r'\1,\n            "terms": "Conditions d\'utilisation"',
    content
)

en_terms_content = """
          "terms": {
            "badge": "LEGAL",
            "title": "Terms of Use",
            "effective_date": "Effective Date: July 2026",
            "last_updated": "Last Updated: July 2026",
            "intro_text": "By accessing or using the AmeriBridge University website, you agree to comply with these Terms of Use. If you do not agree with these terms, you should not use the website. These conditions apply only to the public website and its accessible features.",
            "s1": {
              "title": "1. ACCEPTANCE OF THESE TERMS",
              "p1": "By accessing or using the AmeriBridge University website, you agree to comply with these Terms of Use. If you do not agree with these terms, you should not use the website. These terms govern only the public website and the features provided herein."
            },
            "s2": {
              "title": "2. ABOUT AMERIBRIDGE UNIVERSITY",
              "p1": "AmeriBridge University is an institution developing and offering online education and training programs. Certain programs, accreditations, or authorizations may be in development or subject to official confirmation. Any future programs or services are presented for informational purposes until officially launched."
            },
            "s3": {
              "title": "3. WEBSITE PURPOSE",
              "p1": "The website provides:",
              "li1": "Information about AmeriBridge",
              "li2": "Information about academic programs",
              "li3": "Admissions-related information",
              "li4": "Information on the English program",
              "li5": "An expression of interest form",
              "li6": "Methods to contact AmeriBridge",
              "li7": "Links to a public LMS or other services",
              "p2": "Information may be modified, supplemented, or removed at any time."
            },
            "s4": {
              "title": "4. INFORMATIONAL PURPOSE ONLY",
              "p1": "The general content of this site is provided for informational purposes only. The information does not always constitute a definitive contractual offer. Programs, schedules, conditions, fees, and terms may evolve. The final applicable terms are those officially communicated by AmeriBridge. Users should seek confirmation in case of doubt."
            },
            "s5": {
              "title": "5. EXPRESSION OF INTEREST AND APPLICATION FORMS",
              "p1": "Regarding our forms, including the English program form:",
              "li1": "The form constitutes an expression of interest or pre-registration.",
              "li2": "Its submission does not guarantee admission.",
              "li3": "AmeriBridge may contact you by email, phone, or WhatsApp.",
              "li4": "The information provided must be accurate.",
              "li5": "Users must not send misleading data or data belonging to another person.",
              "li6": "Users must not transmit unrequested sensitive data.",
              "li7": "No spot in any program is guaranteed simply by submitting the form.",
              "p2": "Final admission may require additional steps and validations communicated subsequently."
            },
            "s6": {
              "title": "6. ELIGIBILITY",
              "p1": "Users must be capable of providing valid information and understanding the scope of their request. Users under the age of legal majority in their place of residence should obtain the involvement or consent of a parent or legal guardian where required."
            },
            "s7": {
              "title": "7. USER RESPONSIBILITIES",
              "p1": "The user agrees to:",
              "li1": "Provide accurate information.",
              "li2": "Use the website legally.",
              "li3": "Not impersonate another person.",
              "li4": "Not send misleading content.",
              "li5": "Not attempt to disrupt the website.",
              "li6": "Not bypass security measures.",
              "li7": "Not use the forms for spam.",
              "li8": "Not introduce malicious code.",
              "li9": "Not collect data of other users.",
              "li10": "Not use the website for fraudulent purposes."
            },
            "s8": {
              "title": "8. PROHIBITED USES",
              "p1": "Prohibited uses include:",
              "li1": "Unauthorized access",
              "li2": "Hacking attempts",
              "li3": "Spamming",
              "li4": "Fraud",
              "li5": "Identity theft",
              "li6": "Abusive automated usage",
              "li7": "Mass content scraping",
              "li8": "Infringing on the rights of others",
              "li9": "Distribution of malicious software",
              "li10": "Disrupting the functioning of the website"
            },
            "s9": {
              "title": "9. INTELLECTUAL PROPERTY",
              "p1": "Elements of the site may belong to AmeriBridge or be used under license. This includes:",
              "li1": "Logos and the AmeriBridge name",
              "li2": "Texts and design",
              "li3": "Images and graphic elements",
              "li4": "Educational content, videos, and documents",
              "li5": "Interfaces",
              "p2": "Users may consult the content for personal and non-commercial use. Reproduction, modification, or commercial use without authorization is prohibited, subject to rights permitted by law."
            },
            "s10": {
              "title": "10. TRADEMARKS",
              "p1": "The name, logo, and distinctive AmeriBridge signs must not be used without prior authorization."
            },
            "s11": {
              "title": "11. PROGRAM INFORMATION",
              "p1": "Program descriptions, scheduled dates, and teaching modalities may be updated. Certain programs may be announced as \\\"Coming Soon.\\\" AmeriBridge does not guarantee a launch date, admission, certification, diploma, employment, academic equivalence, credit transfer, or professional recognition unless expressly confirmed in official documents."
            },
            "s12": {
              "title": "12. NO GUARANTEE OF ADMISSION OR OUTCOME",
              "p1": "The use of the website or the submission of a form does not guarantee admission or a spot in a program. Participation in a program does not guarantee employment. AmeriBridge does not guarantee any particular academic or professional outcome; results depend notably on the student's participation and work."
            },
            "s13": {
              "title": "13. FEES AND PAYMENTS",
              "p1": "The public website does not currently process tuition or enrollment payments unless expressly stated on a specific official page. Fees, payment methods, and refund policies will be communicated in separate documents when applicable."
            },
            "s14": {
              "title": "14. THIRD-PARTY SERVICES",
              "p1": "Certain functions may depend on third-party providers, such as Formspree for transmitting forms and our website hosting provider. These providers may have their own terms and privacy policies."
            },
            "s15": {
              "title": "15. EXTERNAL LINKS",
              "p1": "The website may contain links to third-party sites. AmeriBridge does not necessarily control these sites, does not guarantee their content, and recommends users review their respective terms and policies."
            },
            "s16": {
              "title": "16. LMS AND STUDENT ACCESS",
              "p1": "Where the website links to an LMS or Student Login platform, access may be restricted to authorized users. Credentials must remain confidential, and the user is responsible for their account usage. Additional terms may apply to the LMS, and access must not be shared."
            },
            "s17": {
              "title": "17. WEBSITE AVAILABILITY",
              "p1": "AmeriBridge seeks to maintain website availability but it may be temporarily unavailable due to maintenance, updates, technical incidents, or causes beyond its control. We do not guarantee permanent or error-free availability."
            },
            "s18": {
              "title": "18. WEBSITE CHANGES",
              "p1": "AmeriBridge may modify content, add or remove pages, correct errors, update programs, or change certain functionalities. Significant changes to these terms will be reflected by the \\\"Last Updated\\\" date."
            },
            "s19": {
              "title": "19. DISCLAIMER",
              "p1": "AmeriBridge makes reasonable efforts to provide accurate and current information. However, the website may contain errors, omissions or information that becomes outdated."
            },
            "s20": {
              "title": "20. LIMITATION OF LIABILITY",
              "p1": "To the extent permitted by applicable law, AmeriBridge shall not be liable for indirect losses resulting solely from the use or inability to use the website. This does not exclude liability for fraud, willful misconduct, or liabilities that cannot be legally excluded."
            },
            "s21": {
              "title": "21. INDEMNIFICATION",
              "p1": "Users may be required to indemnify AmeriBridge against claims resulting from their illegal use of the website or a serious breach of these Terms of Use."
            },
            "s22": {
              "title": "22. PRIVACY",
              "p1": "Please review our <a href=\\\"privacy-policy.html\\\" style=\\\"color: var(--ab-teal); text-decoration: underline;\\\">Privacy Policy</a> to understand how personal information is collected, used and managed."
            },
            "s23": {
              "title": "23. GOVERNING LAW",
              "p1": "These Terms are governed by the laws applicable in the State of Delaware, United States, without limiting any mandatory rights available to users under applicable law."
            },
            "s24": {
              "title": "24. DISPUTE RESOLUTION",
              "p1": "Before initiating formal proceedings, users are encouraged to contact AmeriBridge so that the matter may be reviewed and, where possible, resolved informally."
            },
            "s25": {
              "title": "25. SEVERABILITY",
              "p1": "If any provision is deemed invalid, the remaining provisions will continue in effect to the extent permitted by law."
            },
            "s26": {
              "title": "26. NO WAIVER",
              "p1": "The failure to immediately enforce any provision does not necessarily constitute a waiver of that provision."
            },
            "s27": {
              "title": "27. ENTIRE AGREEMENT",
              "p1": "These terms govern the use of the public website but do not replace enrollment agreements, academic regulations, or specific terms that may be communicated separately."
            },
            "s28": {
              "title": "28. CHANGES TO THESE TERMS",
              "p1": "AmeriBridge may update these conditions. The \\\"Last Updated\\\" date will be updated accordingly. Continued use of the website after publication may be subject to the updated version, and users are encouraged to review this page regularly."
            },
            "s29": {
              "title": "29. CONTACT US",
              "p1": "<strong>AmeriBridge University</strong><br>1201 North Market Street<br>Suite 111-P25<br>Wilmington, DE 19801<br>United States",
              "email": "Email:",
              "phone": "Phone:"
            },
            "back": "Back to Home"
          },
"""

fr_terms_content = """
          "terms": {
            "badge": "LÉGAL",
            "title": "Conditions d'utilisation",
            "effective_date": "Date de prise d'effet : Juillet 2026",
            "last_updated": "Dernière mise à jour : Juillet 2026",
            "intro_text": "En accédant au site web d'AmeriBridge University ou en l'utilisant, vous acceptez de vous conformer aux présentes Conditions d'utilisation. Si vous n'acceptez pas ces conditions, vous ne devez pas utiliser le site. Ces conditions s'appliquent uniquement au site public et aux fonctionnalités qui y sont accessibles.",
            "s1": {
              "title": "1. ACCEPTATION DE CES CONDITIONS",
              "p1": "En accédant au site web d'AmeriBridge University ou en l'utilisant, vous acceptez de vous conformer aux présentes Conditions d'utilisation. Si vous n'acceptez pas ces conditions, vous ne devez pas utiliser le site. Ces conditions s'appliquent uniquement au site public et aux fonctionnalités qui y sont accessibles."
            },
            "s2": {
              "title": "2. À PROPOS D'AMERIBRIDGE UNIVERSITY",
              "p1": "AmeriBridge University est une institution développant et proposant des programmes d'enseignement et de formation en ligne. Certains programmes, accréditations ou autorisations peuvent être en cours de développement ou soumis à une confirmation officielle. Les éventuels programmes ou services futurs sont présentés à titre informatif jusqu'à leur lancement officiel."
            },
            "s3": {
              "title": "3. OBJECTIF DU SITE",
              "p1": "Le site fournit notamment :",
              "li1": "Des informations sur AmeriBridge",
              "li2": "Des informations sur les programmes académiques",
              "li3": "Des informations relatives aux admissions",
              "li4": "Des informations sur le programme d'anglais",
              "li5": "Un formulaire de manifestation d'intérêt",
              "li6": "Des moyens de contacter AmeriBridge",
              "li7": "Des liens éventuels vers une plateforme LMS ou d'autres services",
              "p2": "Les informations peuvent être modifiées, complétées ou retirées à tout moment."
            },
            "s4": {
              "title": "4. À TITRE INFORMATIF UNIQUEMENT",
              "p1": "Le contenu général de ce site est fourni à titre informatif. Les informations ne constituent pas toujours une offre contractuelle définitive. Les programmes, calendriers, conditions, frais et modalités peuvent évoluer. Les informations définitives applicables sont celles communiquées officiellement par AmeriBridge. L'utilisateur doit demander confirmation en cas de doute."
            },
            "s5": {
              "title": "5. FORMULAIRES DE MANIFESTATION D'INTÉRÊT ET DE CANDIDATURE",
              "p1": "Concernant nos formulaires, notamment le formulaire du programme d'anglais :",
              "li1": "Le formulaire constitue une manifestation d'intérêt ou préinscription.",
              "li2": "Son envoi ne garantit pas une admission.",
              "li3": "AmeriBridge peut vous contacter par e-mail, téléphone ou WhatsApp.",
              "li4": "Les informations fournies doivent être exactes.",
              "li5": "Les utilisateurs ne doivent pas envoyer de données trompeuses ou appartenant à une autre personne.",
              "li6": "Les utilisateurs ne doivent pas transmettre de données sensibles non demandées.",
              "li7": "Aucune place n'est garantie par la seule soumission du formulaire.",
              "p2": "Une admission définitive peut nécessiter des étapes et validations supplémentaires communiquées ultérieurement."
            },
            "s6": {
              "title": "6. ÉLIGIBILITÉ",
              "p1": "Les utilisateurs doivent être capables de fournir des informations valides et de comprendre la portée de leur demande. Les utilisateurs n'ayant pas atteint l'âge de la majorité légale dans leur lieu de résidence doivent obtenir l'implication ou le consentement d'un parent ou d'un tuteur légal lorsque cela est requis."
            },
            "s7": {
              "title": "7. RESPONSABILITÉS DE L'UTILISATEUR",
              "p1": "L'utilisateur s'engage à :",
              "li1": "Fournir des informations exactes.",
              "li2": "Utiliser le site de manière légale.",
              "li3": "Ne pas usurper l'identité d'une autre personne.",
              "li4": "Ne pas envoyer de contenu trompeur.",
              "li5": "Ne pas tenter de perturber le site.",
              "li6": "Ne pas contourner les mesures de sécurité.",
              "li7": "Ne pas utiliser les formulaires pour du spam.",
              "li8": "Ne pas introduire de code malveillant.",
              "li9": "Ne pas collecter les données d'autres utilisateurs.",
              "li10": "Ne pas utiliser le site à des fins frauduleuses."
            },
            "s8": {
              "title": "8. UTILISATIONS INTERDITES",
              "p1": "Les utilisations interdites incluent :",
              "li1": "L'accès non autorisé",
              "li2": "Les tentatives de piratage",
              "li3": "Le spam",
              "li4": "La fraude",
              "li5": "L'usurpation d'identité",
              "li6": "L'utilisation automatisée abusive",
              "li7": "L'extraction massive de contenu",
              "li8": "L'atteinte aux droits d'autrui",
              "li9": "La diffusion de logiciels malveillants",
              "li10": "La perturbation du fonctionnement du site"
            },
            "s9": {
              "title": "9. PROPRIÉTÉ INTELLECTUELLE",
              "p1": "Les éléments du site peuvent appartenir à AmeriBridge ou être utilisés sous licence. Cela inclut notamment :",
              "li1": "Les logos et le nom AmeriBridge",
              "li2": "Les textes et le design",
              "li3": "Les images et éléments graphiques",
              "li4": "Les contenus pédagogiques, vidéos et documents",
              "li5": "Les interfaces",
              "p2": "Les utilisateurs peuvent consulter le contenu pour un usage personnel et non commercial. La reproduction, la modification ou l'utilisation commerciale sans autorisation est interdite, sous réserve des droits permis par la loi."
            },
            "s10": {
              "title": "10. MARQUES DE COMMERCE",
              "p1": "Le nom, le logo et les signes distinctifs d'AmeriBridge ne doivent pas être utilisés sans autorisation préalable."
            },
            "s11": {
              "title": "11. INFORMATIONS SUR LES PROGRAMMES",
              "p1": "Les descriptions des programmes, les dates prévues et les modalités d'enseignement peuvent être mises à jour. Certains programmes peuvent être annoncés comme \\\"Coming Soon\\\". AmeriBridge ne garantit pas une date de lancement, une admission, une certification, un diplôme, un emploi, une équivalence académique, un transfert de crédits ou une reconnaissance professionnelle sauf si cela est expressément confirmé dans des documents officiels."
            },
            "s12": {
              "title": "12. AUCUNE GARANTIE D'ADMISSION OU DE RÉSULTAT",
              "p1": "L'utilisation du site ou l'envoi d'un formulaire ne garantit pas l'admission ou une place dans un programme. La participation à un programme ne garantit pas un emploi. AmeriBridge ne garantit pas de résultat académique ou professionnel particulier ; les résultats dépendent notamment de la participation et du travail de l'étudiant."
            },
            "s13": {
              "title": "13. FRAIS ET PAIEMENTS",
              "p1": "Le site public ne traite actuellement pas les paiements de frais de scolarité ou d'inscription, sauf mention expresse sur une page officielle spécifique. Les frais, les modalités de paiement et les conditions de remboursement seront communiqués dans des documents distincts lorsqu'ils s'appliqueront."
            },
            "s14": {
              "title": "14. SERVICES TIERS",
              "p1": "Certaines fonctionnalités peuvent dépendre de prestataires tiers, tels que Formspree pour la transmission des formulaires et notre fournisseur d'hébergement. Ces prestataires peuvent avoir leurs propres conditions et politiques de confidentialité."
            },
            "s15": {
              "title": "15. LIENS EXTERNES",
              "p1": "Le site peut contenir des liens vers des sites tiers. AmeriBridge ne contrôle pas nécessairement ces sites, ne garantit pas leur contenu et recommande aux utilisateurs de consulter leurs propres conditions et politiques."
            },
            "s16": {
              "title": "16. ACCÈS LMS ET ÉTUDIANT",
              "p1": "Si le site contient un lien vers une plateforme LMS ou un espace étudiant, l'accès peut être réservé aux utilisateurs autorisés. Les identifiants doivent rester confidentiels et l'utilisateur est responsable de l'utilisation de son compte. Des conditions supplémentaires peuvent s'appliquer au LMS et l'accès ne doit pas être partagé."
            },
            "s17": {
              "title": "17. DISPONIBILITÉ DU SITE",
              "p1": "AmeriBridge cherche à maintenir le site accessible, mais il peut être temporairement indisponible en raison de maintenance, mises à jour, incidents techniques ou causes indépendantes de sa volonté. Nous ne garantissons pas une disponibilité permanente ou sans erreur."
            },
            "s18": {
              "title": "18. MODIFICATIONS DU SITE",
              "p1": "AmeriBridge peut modifier le contenu, ajouter ou retirer des pages, corriger des erreurs, mettre à jour les programmes ou modifier certaines fonctionnalités. Les changements importants des présentes conditions seront reflétés par la date \\\"Dernière mise à jour\\\"."
            },
            "s19": {
              "title": "19. CLAUSE DE NON-RESPONSABILITÉ",
              "p1": "AmeriBridge déploie des efforts raisonnables pour fournir des informations exactes et à jour. Cependant, le site peut comporter des erreurs, des omissions ou des informations devenues obsolètes."
            },
            "s20": {
              "title": "20. LIMITATION DE RESPONSABILITÉ",
              "p1": "Dans les limites autorisées par la loi, AmeriBridge ne sera pas responsable des pertes indirectes résultant uniquement de l'utilisation ou de l'impossibilité d'utiliser le site. Cela n'exclut pas la responsabilité pour fraude, faute intentionnelle ou les responsabilités qui ne peuvent légalement être exclues."
            },
            "s21": {
              "title": "21. INDEMNISATION",
              "p1": "Les utilisateurs peuvent être tenus d'indemniser AmeriBridge contre les réclamations résultant d'une utilisation illégale du site ou d'une violation grave des présentes Conditions d'utilisation."
            },
            "s22": {
              "title": "22. CONFIDENTIALITÉ",
              "p1": "Veuillez consulter notre <a href=\\\"privacy-policy.html\\\" style=\\\"color: var(--ab-teal); text-decoration: underline;\\\">Politique de confidentialité</a> pour comprendre comment les informations personnelles sont collectées, utilisées et gérées."
            },
            "s23": {
              "title": "23. DROIT APPLICABLE",
              "p1": "Ces conditions sont régies par les lois applicables dans l'État du Delaware, aux États-Unis, sous réserve des règles obligatoires qui peuvent protéger les utilisateurs dans leur juridiction."
            },
            "s24": {
              "title": "24. RÈGLEMENT DES DIFFÉRENDS",
              "p1": "Avant d'engager une procédure formelle, les utilisateurs sont invités à contacter AmeriBridge afin que le problème puisse être examiné et, si possible, résolu à l'amiable."
            },
            "s25": {
              "title": "25. DIVISIBILITÉ",
              "p1": "Si une disposition est jugée invalide, les autres dispositions restent applicables dans la mesure permise par la loi."
            },
            "s26": {
              "title": "26. NON-RENONCIATION",
              "p1": "Le fait de ne pas appliquer immédiatement une disposition ne constitue pas nécessairement une renonciation à cette disposition."
            },
            "s27": {
              "title": "27. INTÉGRALITÉ DE L'ACCORD",
              "p1": "Ces conditions régissent l'utilisation du site public, mais elles ne remplacent pas les contrats d'inscription, les règlements académiques ou les conditions particulières qui pourraient être communiqués séparément."
            },
            "s28": {
              "title": "28. MODIFICATIONS DE CES CONDITIONS",
              "p1": "AmeriBridge peut mettre à jour ces conditions. La date \\\"Dernière mise à jour\\\" sera modifiée en conséquence. L'utilisation continue du site après publication peut être soumise à la version mise à jour, et les utilisateurs sont invités à consulter régulièrement cette page."
            },
            "s29": {
              "title": "29. NOUS CONTACTER",
              "p1": "<strong>AmeriBridge University</strong><br>1201 North Market Street<br>Suite 111-P25<br>Wilmington, DE 19801<br>United States",
              "email": "E-mail :",
              "phone": "Téléphone :"
            },
            "back": "Retour à l'accueil"
          },
"""

# Insert into English translations before the closing brace of the en object
content = re.sub(r'("privacy": \{[\s\S]*?\n\s*\})', r'\1,\n' + en_terms_content.rstrip(), content, count=1)

# Insert into French translations before the closing brace of the fr object
content = re.sub(r'("privacy": \{[\s\S]*?\n\s*\})', r'\1,\n' + fr_terms_content.rstrip(), content)

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(content)

