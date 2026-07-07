import os
import glob

# Define exact replacements
replacements_en = {
    "Professional Courses / Certificates": "Courses / Professional Certificates",
    "Professional Course / Certificate": "Courses / Professional Certificates",
    "Professional Certificate Courses": "Courses / Professional Certificates",
    "Courses / Certificates": "Courses / Professional Certificates",
    "Certificate Courses": "Courses / Professional Certificates",
}

replacements_fr = {
    "Cours professionnels / Certificats": "Cours / Certifications professionnelles",
    "Cours / Certificats": "Cours / Certifications professionnelles",
}

files_to_check = glob.glob("**/*.html", recursive=True) + glob.glob("**/*.js", recursive=True) + glob.glob("**/*.py", recursive=True)

# Remove the script itself from the list to avoid modifying it while running
if "replace_courses.py" in files_to_check:
    files_to_check.remove("replace_courses.py")

modified_files = []

for file_path in files_to_check:
    # Skip node_modules or .gemini if they exist
    if "node_modules" in file_path or ".gemini" in file_path or ".git" in file_path:
        continue
        
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except:
        continue

    original_content = content
    
    # Apply English replacements
    for old, new in replacements_en.items():
        content = content.replace(old, new)
        
    # Apply French replacements
    for old, new in replacements_fr.items():
        content = content.replace(old, new)
        
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        modified_files.append(file_path)

print("Modified files:")
for f in modified_files:
    print(f)
