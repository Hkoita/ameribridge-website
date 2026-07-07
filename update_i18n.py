import re

with open('js/i18n.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Add to English footer
content = re.sub(
    r'("footer":\s*{[\s\S]*?"contact":\s*"Contact Us")',
    r'\1,\n            "privacy": "Privacy Policy"',
    content
)

# Add to French footer
content = re.sub(
    r'("footer":\s*{[\s\S]*?"contact":\s*"Nous contacter")',
    r'\1,\n            "privacy": "Politique de confidentialité"',
    content
)

en_privacy_content = """
          "privacy": {
            "badge": "LEGAL",
            "title": "Privacy Policy",
            "effective_date": "Effective Date: July 2026",
            "last_updated": "Last Updated: July 2026",
            "intro_text": "AmeriBridge University respects your privacy and is committed to handling personal information responsibly. This Privacy Policy explains what information may be collected when you use our website, how it may be used, when it may be shared, and the choices available to you. This policy applies to the public AmeriBridge website and the forms accessible on it.",
            "s1": {
              "title": "1. INFORMATION WE COLLECT",
              "sub1": {
                "title": "Information provided directly by users",
                "p1": "We may collect information you voluntarily provide through our online forms, such as our Expression of Interest form. This may include:",
                "li1": "Full name",
                "li2": "Email address",
                "li3": "WhatsApp or phone number",
                "li4": "Country of residence",
                "li5": "Current English level",
                "li6": "Preferred class schedule",
                "li7": "Learning goals",
                "li8": "Motivation or message",
                "li9": "Program and session of interest",
                "li10": "Consent to be contacted",
                "li11": "Any other information voluntarily provided in free-text fields",
                "p2": "Please note that the current form is an expression of interest and does not constitute a final admission application."
              },
              "sub2": {
                "title": "Information collected automatically",
                "p1": "When you visit our website, certain technical information may be collected automatically by our hosting providers and technical infrastructure to ensure the security and proper functioning of the site. This may include:",
                "li1": "IP address",
                "li2": "Browser type and version",
                "li3": "Device type",
                "li4": "Operating system",
                "li5": "Date and time of access",
                "li6": "Pages visited",
                "li7": "Referring page",
                "li8": "Technical logs necessary for security and operation"
              }
            },
            "s2": {
              "title": "2. HOW WE USE INFORMATION",
              "p1": "The information we collect may be used to:",
              "li1": "Respond to your requests and inquiries",
              "li2": "Provide information about the English program or other academic offerings",
              "li3": "Contact individuals who have expressed interest in our programs",
              "li4": "Provide support and guidance",
              "li5": "Improve the functioning and experience of our website",
              "li6": "Protect the website against abuse, spam, or fraudulent activities",
              "li7": "Comply with applicable legal obligations",
              "li8": "Maintain a record of consents and communications where necessary",
              "p2": "AmeriBridge University does not sell personal information."
            },
            "s3": {
              "title": "3. EXPRESSION OF INTEREST FORM",
              "p1": "When you submit the expression of interest form for the September 2026 English program:",
              "li1": "The information is used to evaluate your request and respond appropriately.",
              "li2": "The AmeriBridge team may contact you via email, phone, or WhatsApp.",
              "li3": "Submitting the form does not guarantee admission.",
              "li4": "No banking or payment information is requested.",
              "li5": "No passwords are requested.",
              "li6": "No identity documents are required at this stage.",
              "li7": "Please do not include highly sensitive personal information in free-text fields."
            },
            "s4": {
              "title": "4. SERVICE PROVIDERS AND THIRD PARTIES",
              "p1": "We may use third-party service providers to operate website features and process form submissions. These providers process information on our behalf or according to their own applicable terms and privacy policies.",
              "p2": "Currently, our website utilizes:",
              "li1": "<strong>Formspree</strong> to securely transmit and process form submissions.",
              "li2": "A web hosting provider for serving the website securely."
            },
            "s5": {
              "title": "5. COOKIES AND SIMILAR TECHNOLOGIES",
              "p1": "Our website uses local storage (localStorage) exclusively to remember your preferred language selection (e.g., English or French) to improve your browsing experience. We do not place tracking, advertising, or non-essential analytical cookies. However, third-party services integrated into the site may employ their own technologies in accordance with their privacy policies."
            },
            "s6": {
              "title": "6. HOW WE SHARE INFORMATION",
              "p1": "We may share information only when necessary with:",
              "li1": "Authorized members of the AmeriBridge team.",
              "li2": "Technical service providers assisting in the operation of the website.",
              "li3": "Competent authorities or bodies when required by law.",
              "li4": "Professional advisors if necessary.",
              "p2": "We do not sell or rent personal information to third parties for advertising purposes."
            },
            "s7": {
              "title": "7. DATA RETENTION",
              "p1": "We retain personal information only for as long as reasonably necessary to respond to requests, manage program interest, maintain appropriate records, comply with applicable obligations, and protect our legitimate interests. Data may be deleted or anonymized when it is no longer necessary, subject to applicable obligations."
            },
            "s8": {
              "title": "8. DATA SECURITY",
              "p1": "AmeriBridge takes reasonable administrative and technical measures designed to protect personal information. However, no method of transmission or electronic storage can be guaranteed to be completely secure."
            },
            "s9": {
              "title": "9. INTERNATIONAL USERS AND DATA TRANSFERS",
              "p1": "As our website may be accessed internationally, information may be processed in the United States or other countries where our service providers operate. Data protection rules may differ depending on the country."
            },
            "s10": {
              "title": "10. PRIVACY RIGHTS AND REQUESTS",
              "p1": "Depending on your location and applicable law, you may have the right to:",
              "li1": "Request access to your data.",
              "li2": "Request correction of inaccuracies.",
              "li3": "Request deletion.",
              "li4": "Request a copy of your data.",
              "li5": "Withdraw consent for future communications.",
              "li6": "Object to certain processing where permitted by law.",
              "li7": "File a complaint with a competent authority.",
              "p2": "These rights may depend on jurisdiction and be subject to legal exceptions. To exercise a request, please email us at <a href=\"mailto:contact@ameribridge-univ.org\" style=\"color: var(--ab-teal); text-decoration: underline;\">contact@ameribridge-univ.org</a>. We may request reasonable information to verify the identity of the requester."
            },
            "s11": {
              "title": "11. DELAWARE PRIVACY NOTICE",
              "p1": "Residents of Delaware may have additional privacy rights under applicable state law. Where such law applies, requests may be submitted using the contact information provided below."
            },
            "s12": {
              "title": "12. CHILDREN’S PRIVACY",
              "p1": "Our website is not directed to children under the age of 13, and we do not knowingly seek to collect personal information from children under 13 through the expression-of-interest form. If a parent or guardian believes a child has transmitted information, they may contact us."
            },
            "s13": {
              "title": "13. EXTERNAL LINKS",
              "p1": "The website may contain links to other sites. AmeriBridge is not responsible for their privacy policies, and we invite users to consult the policies of external sites."
            },
            "s14": {
              "title": "14. CHANGES TO THIS POLICY",
              "p1": "AmeriBridge may update this policy. The \"Last Updated\" date will be modified when a new version is published."
            },
            "s15": {
              "title": "15. CONTACT US",
              "p1": "<strong>AmeriBridge University</strong><br>1201 North Market Street<br>Suite 111-P25<br>Wilmington, DE 19801<br>United States",
              "email": "Email:",
              "phone": "Phone:"
            },
            "back": "Back to Home"
          },
"""

fr_privacy_content = """
          "privacy": {
            "badge": "LÉGAL",
            "title": "Politique de confidentialité",
            "effective_date": "Date de prise d'effet : Juillet 2026",
            "last_updated": "Dernière mise à jour : Juillet 2026",
            "intro_text": "AmeriBridge University respecte votre vie privée et s'engage à traiter vos informations personnelles de manière responsable. Cette politique de confidentialité explique quelles informations peuvent être collectées lorsque vous utilisez notre site web, comment elles peuvent être utilisées, quand elles peuvent être partagées et les choix qui s'offrent à vous. Cette politique s'applique au site public d'AmeriBridge et aux formulaires qui y sont accessibles.",
            "s1": {
              "title": "1. INFORMATIONS QUE NOUS COLLECTONS",
              "sub1": {
                "title": "Informations fournies directement par les utilisateurs",
                "p1": "Nous pouvons collecter les informations que vous fournissez volontairement via nos formulaires en ligne, tels que notre formulaire de manifestation d'intérêt. Cela peut inclure :",
                "li1": "Nom complet",
                "li2": "Adresse e-mail",
                "li3": "Numéro WhatsApp ou de téléphone",
                "li4": "Pays de résidence",
                "li5": "Niveau d'anglais actuel",
                "li6": "Préférence d'horaire de cours",
                "li7": "Objectifs d'apprentissage",
                "li8": "Motivation ou message",
                "li9": "Programme et session d'intérêt",
                "li10": "Consentement pour être contacté",
                "li11": "Toute autre information volontairement fournie dans les champs libres",
                "p2": "Veuillez noter que le formulaire actuel est une manifestation d'intérêt et ne constitue pas une demande d'admission définitive."
              },
              "sub2": {
                "title": "Informations collectées automatiquement",
                "p1": "Lorsque vous visitez notre site web, certaines informations techniques peuvent être collectées automatiquement par nos prestataires d'hébergement et notre infrastructure technique pour garantir la sécurité et le bon fonctionnement du site. Cela peut inclure :",
                "li1": "Adresse IP",
                "li2": "Type et version du navigateur",
                "li3": "Type d'appareil",
                "li4": "Système d'exploitation",
                "li5": "Date et heure d'accès",
                "li6": "Pages visitées",
                "li7": "Page de provenance",
                "li8": "Journaux techniques nécessaires à la sécurité et au fonctionnement"
              }
            },
            "s2": {
              "title": "2. COMMENT NOUS UTILISONS LES INFORMATIONS",
              "p1": "Les informations que nous collectons peuvent être utilisées pour :",
              "li1": "Répondre à vos demandes et questions",
              "li2": "Fournir des informations sur le programme d'anglais ou d'autres offres académiques",
              "li3": "Contacter les personnes ayant manifesté leur intérêt pour nos programmes",
              "li4": "Fournir un support et des conseils",
              "li5": "Améliorer le fonctionnement et l'expérience de notre site web",
              "li6": "Protéger le site web contre les abus, le spam ou les activités frauduleuses",
              "li7": "Respecter les obligations légales applicables",
              "li8": "Conserver une trace des consentements et communications lorsque nécessaire",
              "p2": "AmeriBridge University ne vend pas d'informations personnelles."
            },
            "s3": {
              "title": "3. FORMULAIRE DE MANIFESTATION D'INTÉRÊT",
              "p1": "Lorsque vous soumettez le formulaire de manifestation d'intérêt pour le programme d'anglais de septembre 2026 :",
              "li1": "Les informations sont utilisées pour évaluer votre demande et y répondre de manière appropriée.",
              "li2": "L'équipe d'AmeriBridge peut vous contacter par e-mail, téléphone ou WhatsApp.",
              "li3": "L'envoi du formulaire ne garantit pas l'admission.",
              "li4": "Aucune information bancaire ou de paiement n'est demandée.",
              "li5": "Aucun mot de passe n'est demandé.",
              "li6": "Aucun document d'identité n'est requis à ce stade.",
              "li7": "Veuillez ne pas inclure d'informations personnelles particulièrement sensibles dans les champs libres."
            },
            "s4": {
              "title": "4. PRESTATAIRES DE SERVICES ET TIERS",
              "p1": "Nous pouvons faire appel à des prestataires de services tiers pour exploiter les fonctionnalités du site web et traiter les soumissions de formulaires. Ces prestataires traitent les informations pour notre compte ou conformément à leurs propres conditions et politiques de confidentialité applicables.",
              "p2": "Actuellement, notre site web utilise :",
              "li1": "<strong>Formspree</strong> pour transmettre et traiter les soumissions de formulaires en toute sécurité.",
              "li2": "Un fournisseur d'hébergement web pour servir le site web de manière sécurisée."
            },
            "s5": {
              "title": "5. COOKIES ET TECHNOLOGIES SIMILAIRES",
              "p1": "Notre site web utilise le stockage local (localStorage) exclusivement pour mémoriser votre sélection de langue préférée (ex. anglais ou français) afin d'améliorer votre expérience de navigation. Nous ne plaçons pas de cookies de suivi, publicitaires ou analytiques non essentiels. Cependant, les services tiers intégrés au site peuvent utiliser leurs propres technologies conformément à leurs politiques de confidentialité."
            },
            "s6": {
              "title": "6. COMMENT NOUS PARTAGEONS LES INFORMATIONS",
              "p1": "Nous pouvons partager des informations uniquement lorsque cela est nécessaire avec :",
              "li1": "Les membres autorisés de l'équipe d'AmeriBridge.",
              "li2": "Les prestataires techniques participant au fonctionnement du site web.",
              "li3": "Les autorités ou organismes compétents lorsque la loi l'exige.",
              "li4": "Des conseillers professionnels si nécessaire.",
              "p2": "Nous ne vendons ni ne louons les informations personnelles à des tiers à des fins publicitaires."
            },
            "s7": {
              "title": "7. CONSERVATION DES DONNÉES",
              "p1": "Nous ne conservons les informations personnelles que le temps raisonnablement nécessaire pour répondre aux demandes, gérer l'intérêt pour le programme, conserver des dossiers appropriés, respecter les obligations applicables et protéger nos intérêts légitimes. Les données peuvent être supprimées ou anonymisées lorsqu'elles ne sont plus nécessaires, sous réserve des obligations applicables."
            },
            "s8": {
              "title": "8. SÉCURITÉ DES DONNÉES",
              "p1": "AmeriBridge prend des mesures administratives et techniques raisonnables visant à protéger les informations personnelles. Cependant, aucune méthode de transmission ou de stockage électronique ne peut être garantie comme totalement sécurisée."
            },
            "s9": {
              "title": "9. UTILISATEURS INTERNATIONAUX ET TRANSFERTS DE DONNÉES",
              "p1": "Étant donné que notre site web peut être consulté à l'échelle internationale, les informations peuvent être traitées aux États-Unis ou dans d'autres pays où nos prestataires de services opèrent. Les règles de protection des données peuvent différer selon les pays."
            },
            "s10": {
              "title": "10. DROITS RELATIFS À LA VIE PRIVÉE ET DEMANDES",
              "p1": "Selon votre lieu de résidence et la législation applicable, vous pouvez avoir le droit de :",
              "li1": "Demander l'accès à vos données.",
              "li2": "Demander la correction des inexactitudes.",
              "li3": "Demander la suppression.",
              "li4": "Demander une copie de vos données.",
              "li5": "Retirer votre consentement pour les communications futures.",
              "li6": "Vous opposer à certains traitements lorsque la loi le permet.",
              "li7": "Déposer une plainte auprès d'une autorité compétente.",
              "p2": "Ces droits peuvent dépendre de la juridiction et être soumis à des exceptions légales. Pour exercer une demande, veuillez nous envoyer un e-mail à <a href=\"mailto:contact@ameribridge-univ.org\" style=\"color: var(--ab-teal); text-decoration: underline;\">contact@ameribridge-univ.org</a>. Nous pouvons demander des informations raisonnables pour vérifier l'identité du demandeur."
            },
            "s11": {
              "title": "11. AVIS DE CONFIDENTIALITÉ POUR LE DELAWARE",
              "p1": "Les résidents du Delaware peuvent avoir des droits supplémentaires en matière de confidentialité en vertu de la législation de l'État applicable. Lorsque cette législation s'applique, les demandes peuvent être soumises en utilisant les coordonnées fournies ci-dessous."
            },
            "s12": {
              "title": "12. CONFIDENTIALITÉ DES ENFANTS",
              "p1": "Notre site web ne s'adresse pas aux enfants de moins de 13 ans, et nous ne cherchons pas sciemment à collecter des informations personnelles auprès d'enfants de moins de 13 ans par le biais du formulaire de manifestation d'intérêt. Si un parent ou un tuteur pense qu'un enfant a transmis des informations, il peut nous contacter."
            },
            "s13": {
              "title": "13. LIENS EXTERNES",
              "p1": "Le site web peut contenir des liens vers d'autres sites. AmeriBridge n'est pas responsable de leurs politiques de confidentialité, et nous invitons les utilisateurs à consulter les politiques des sites externes."
            },
            "s14": {
              "title": "14. MODIFICATIONS DE CETTE POLITIQUE",
              "p1": "AmeriBridge peut mettre à jour cette politique. La date de \"Dernière mise à jour\" sera modifiée lorsqu'une nouvelle version sera publiée."
            },
            "s15": {
              "title": "15. NOUS CONTACTER",
              "p1": "<strong>AmeriBridge University</strong><br>1201 North Market Street<br>Suite 111-P25<br>Wilmington, DE 19801<br>United States",
              "email": "E-mail :",
              "phone": "Téléphone :"
            },
            "back": "Retour à l'accueil"
          },
"""

# Insert into English translations
content = re.sub(r'("faq_a4": "[^"]*"\s*)\n\s*}\s*}\s*},', r'\1\n          },\n' + en_privacy_content.rstrip() + '\n        }\n      },', content)

# Insert into French translations
content = re.sub(r'("faq_a4": "[^"]*"\s*)\n\s*}\s*}\s*}\s*}\s*$', r'\1\n          },\n' + fr_privacy_content.rstrip() + '\n        }\n      }\n    }\n  });', content)

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(content)

