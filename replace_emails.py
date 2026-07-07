import os
import glob

def replace_emails():
    directory = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/"
    
    # Files to process: all html and js files
    files_to_process = []
    files_to_process.extend(glob.glob(os.path.join(directory, "*.html")))
    files_to_process.extend(glob.glob(os.path.join(directory, "js", "*.js")))
    
    for filepath in files_to_process:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        new_content = content.replace("contact@ameribridge-university.com", "contact@ameribridge-univ.org")
        new_content = new_content.replace("admissions@ameribridge-university.com", "admissions@ameribridge-univ.org")
        new_content = new_content.replace("support@ameribridge-university.com", "support@ameribridge-univ.org")
        new_content = new_content.replace("programs@ameribridge-university.com", "programs@ameribridge-univ.org")
        
        # Also replace any stray ameribridge-university.com emails just in case
        new_content = new_content.replace("@ameribridge-university.com", "@ameribridge-univ.org")
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {os.path.basename(filepath)}")

if __name__ == "__main__":
    replace_emails()
    print("Email replacement complete.")
