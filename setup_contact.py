import os
import glob
import re

css_code = """
/* Contact Page Specific Styles */
.contact-hero {
  background: linear-gradient(135deg, var(--ab-navy-2) 0%, var(--ab-navy) 100%);
  padding: 180px 0 100px;
  color: var(--ab-white);
  text-align: center;
}

.contact-hero h1 {
  font-size: clamp(2.5rem, 5vw, 4rem);
  margin-bottom: 20px;
  background: linear-gradient(to right, #FFFFFF, #E5E7EB);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.contact-grid {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 60px;
  margin-top: -60px;
  position: relative;
  z-index: 10;
}

.contact-form-wrapper {
  background: var(--ab-white);
  border-radius: var(--ab-radius);
  padding: 50px;
  box-shadow: var(--ab-shadow);
  border: 1px solid rgba(0, 31, 63, 0.05);
}

.contact-form-wrapper h2 {
  font-size: 2rem;
  color: var(--ab-navy);
  margin-bottom: 10px;
}

.contact-form-wrapper > p {
  color: var(--ab-muted);
  margin-bottom: 30px;
  font-size: 1.1rem;
}

.contact-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  font-weight: 600;
  font-size: 0.95rem;
  color: var(--ab-navy);
}

.form-group input,
.form-group select,
.form-group textarea {
  padding: 16px;
  border-radius: 12px;
  border: 1px solid var(--ab-border);
  background: var(--ab-bg);
  font-family: inherit;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--ab-teal);
  box-shadow: 0 0 0 4px var(--ab-soft-teal);
  background: var(--ab-white);
}

.contact-info-wrapper {
  display: flex;
  flex-direction: column;
  gap: 30px;
  padding-top: 60px;
}

.info-card {
  display: flex;
  gap: 20px;
  align-items: flex-start;
}

.icon-circle {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: var(--ab-soft-teal);
  color: var(--ab-teal);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  flex-shrink: 0;
}

.info-card h3 {
  font-size: 1.2rem;
  color: var(--ab-navy);
  margin-bottom: 5px;
}

.info-card p, .info-card a {
  color: var(--ab-muted);
  line-height: 1.6;
  text-decoration: none;
  transition: color 0.3s ease;
}

.info-card a:hover {
  color: var(--ab-teal);
}

.highlight-card {
  margin-top: 20px;
  background: linear-gradient(135deg, var(--ab-navy) 0%, var(--ab-navy-2) 100%);
  border-radius: 20px;
  padding: 30px;
  color: var(--ab-white);
}

.highlight-card h3 {
  color: var(--ab-white);
}

.highlight-card p {
  color: rgba(255, 255, 255, 0.8);
}

@media (max-width: 992px) {
  .contact-grid {
    grid-template-columns: 1fr;
    margin-top: 0;
  }
  .contact-info-wrapper {
    padding-top: 0;
  }
}

@media (max-width: 768px) {
  .contact-form-wrapper {
    padding: 30px 20px;
  }
  .contact-hero {
    padding: 140px 0 60px;
  }
}
"""

def append_css():
    css_path = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/css/styles.css"
    with open(css_path, "r", encoding="utf-8") as f:
        content = f.read()
    if ".contact-hero" not in content:
        with open(css_path, "a", encoding="utf-8") as f:
            f.write(css_code)
        print("CSS appended.")

def update_hrefs():
    directory = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/"
    for file_path in glob.glob(os.path.join(directory, "*.html")):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # We need to replace exactly `<a href="#contact"` with `<a href="contact.html"`
        # and maybe `href="#contact"` inside dropdowns if any.
        new_content = content.replace('href="#contact"', 'href="contact.html"')
        
        if new_content != content:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_content)
            print(f"Updated links in {os.path.basename(file_path)}")

def update_i18n():
    i18n_path = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/js/i18n.js"
    with open(i18n_path, "r", encoding="utf-8") as f:
        content = f.read()

    en_keys = """
          "contact": {
            "hero": {
              "title": "Contact AmeriBridge University",
              "subtitle": "We are here to answer your questions and guide you through your academic journey."
            },
            "form": {
              "title": "Send us a message",
              "subtitle": "Fill out the form below and our team will get back to you within 24-48 hours.",
              "name": "Full Name",
              "namePlaceholder": "John Doe",
              "email": "Email Address",
              "subject": "Subject",
              "subjectSelect": "Select a subject",
              "optAdmissions": "Admissions",
              "optSupport": "Student Support",
              "optPrograms": "Programs Information",
              "optOther": "Other",
              "message": "Message",
              "messagePlaceholder": "How can we help you?",
              "submit": "Send Message"
            },
            "info": {
              "addressTitle": "Headquarters",
              "emailTitle": "Email",
              "phoneTitle": "Phone",
              "supportTitle": "Admissions & Student Support",
              "supportText": "Our dedicated support team is available Monday through Friday, 9:00 AM to 5:00 PM (EST) to assist you with your application or enrollment process.",
              "readFaq": "Read our FAQ"
            }
          },"""
    
    fr_keys = """
          "contact": {
            "hero": {
              "title": "Contactez AmeriBridge University",
              "subtitle": "Nous sommes là pour répondre à vos questions et vous guider dans votre parcours académique."
            },
            "form": {
              "title": "Envoyez-nous un message",
              "subtitle": "Remplissez le formulaire ci-dessous et notre équipe vous répondra sous 24-48 heures.",
              "name": "Nom Complet",
              "namePlaceholder": "Jean Dupont",
              "email": "Adresse Email",
              "subject": "Sujet",
              "subjectSelect": "Sélectionnez un sujet",
              "optAdmissions": "Admissions",
              "optSupport": "Soutien aux Étudiants",
              "optPrograms": "Informations sur les Programmes",
              "optOther": "Autre",
              "message": "Message",
              "messagePlaceholder": "Comment pouvons-nous vous aider ?",
              "submit": "Envoyer le Message"
            },
            "info": {
              "addressTitle": "Siège Social",
              "emailTitle": "Email",
              "phoneTitle": "Téléphone",
              "supportTitle": "Admissions et Soutien",
              "supportText": "Notre équipe de soutien dévouée est disponible du lundi au vendredi, de 9h00 à 17h00 (EST) pour vous assister dans votre candidature ou inscription.",
              "readFaq": "Lire notre FAQ"
            }
          },"""

    if '"contact": {' not in content:
        # Insert en_keys right after "nav": { ... }, "home": { ... }, "footer": { ... }
        # The easiest way is to replace `"footer": {` with `"contact": { ... },\n          "footer": {`
        content = content.replace('"footer": {', en_keys.lstrip() + '\n          "footer": {', 1)
        # For fr, we replace the second occurrence of "footer": {
        content = content.replace('"footer": {', fr_keys.lstrip() + '\n          "footer": {', 1)
        
        with open(i18n_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Updated i18n keys.")

if __name__ == "__main__":
    append_css()
    update_hrefs()
    update_i18n()
