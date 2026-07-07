import os

dir_path = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE"

replacements = [
    ("professional certificate programs", "professional courses / certificates"),
    ("Certificate programs", "Courses / Professional Certificates")
]

for root, _, files in os.walk(dir_path):
    if "node_modules" in root or ".git" in root: continue
    for f in files:
        if f.endswith(".html") or f.endswith(".js"):
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()
            
            new_content = content
            for old_text, new_text in replacements:
                new_content = new_content.replace(old_text, new_text)
            
            if content != new_content:
                with open(path, "w", encoding="utf-8") as file:
                    file.write(new_content)
                print(f"Updated {f}")
