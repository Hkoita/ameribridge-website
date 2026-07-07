import os
import re

dir_path = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE"

replacements = [
    # English specific
    ("Courses / Professional Certificates", "Courses / Professional Certificates"),
    ("Available Courses / Professional Certificates", "Available Courses / Professional Certificates"),
    ("View Courses / Professional Certificates", "View Courses / Professional Certificates"),
    ("Back to Courses / Professional Certificates", "Back to Courses / Professional Certificates"),
    ("Back to Certificates", "Back to Courses / Professional Certificates"),
    ("Explore Courses / Professional Certificates", "Explore Courses / Professional Certificates"),
    ("Courses / Professional Certificates", "Courses / Professional Certificates"),
    ("Certificate Course", "Course / Certificate"),
    ("Certificate Programs", "Courses / Professional Certificates"),
    ("certificate courses", "courses / certificates"), # for i18n lowercase
    ("certificate program", "certificate program"), # check if needs replace, user said "Certificate program : 12 credit hours" -> maybe "Course / Certificate : 12 credit hours" -> Wait, user said "Conserver 'certificate' lorsqu’il désigne réellement le document... Remplacer seulement les usages où 'Courses / Professional Certificates' désigne la catégorie de formations." So I'll stick to the exact list.
    
    # French specific
    ("Cours Certifiants", "Cours / Certifications professionnelles"),
    ("les certificats ?", "les cours / certificats ?"),
    ("Certificats", "Cours / Certifications professionnelles") # Wait! This might break things like "Retour aux Cours / Certifications professionnelles" if done blindly. Let's be careful.
]

# Better approach for French:
# "Informations sur les Masters, Doctorats et Certificats." -> "... et Cours / Certifications professionnelles."
# "Sélectionnez Cours Certifiants" -> "Sélectionnez Cours / Certifications professionnelles"
# "Qui dois-je contacter pour les certificats ?" -> "... pour les cours / certificats ?"
# "optCert\": \"Certificats\"" -> "optCert\": \"Cours / Certifications professionnelles\""

french_replacements = [
    ("Cours Certifiants", "Cours / Certifications professionnelles"),
    ("pour les certificats ?", "pour les cours / certificats ?"),
    ("Doctorats et Certificats.", "Doctorats et Cours / Certifications professionnelles."),
    ("\"optCert\": \"Certificats\"", "\"optCert\": \"Cours / Certifications professionnelles\"")
]

all_replacements = replacements[:10] + french_replacements

for root, _, files in os.walk(dir_path):
    if "node_modules" in root or ".git" in root: continue
    for f in files:
        if f.endswith(".html") or f.endswith(".js"):
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()
            
            new_content = content
            for old_text, new_text in all_replacements:
                new_content = new_content.replace(old_text, new_text)
            
            # Special case for "Certificate program : <span class=\"highlight-gold\">12</span> credit hours" -> "Course / Certificate : <span class=\"highlight-gold\">12</span> credit hours"
            # It was in admissions.html line 534
            new_content = new_content.replace("Certificate program :", "Course / Certificate :")
            
            # Also "certificate course."
            new_content = new_content.replace("certificate course.", "course / certificate.")
            
            if content != new_content:
                with open(path, "w", encoding="utf-8") as file:
                    file.write(new_content)
                print(f"Updated {f}")

