import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
apply_texts = [
    'Apply', 'Apply Now', 'Apply Today', 'Apply Online', 'Start Application', 
    'Submit Application', 'Register', 'Register Now', 'Enroll Now', 
    'Postuler', "S'inscrire", 'Commencer la candidature', 'Register Your Interest'
]
target_url = "english-program-september-2026.html#interest-form"

total_buttons_modified = 0

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    def replace_href(match):
        global total_buttons_modified
        tag = match.group(0)
        inner_text = re.sub(r'<[^>]*>', '', tag).strip()
        
        is_apply = False
        
        for t in apply_texts:
            if inner_text.lower() == t.lower():
                is_apply = True
                break
                
        if ('data-i18n="nav.apply"' in tag or 
            'data-i18n="home.hero.btnApply"' in tag or 
            'data-i18n="programs.btnApply"' in tag or 
            'data-i18n="footer.apply"' in tag or 
            'data-i18n="home.englishLaunch.btnPrimary"' in tag):
            is_apply = True
            
        if is_apply:
            if f'href="{target_url}"' not in tag and f"href='{target_url}'" not in tag:
                new_tag = re.sub(r'href=(["\'])(.*?)\1', f'href="{target_url}"', tag)
                if new_tag != tag:
                    print(f"[{file}] Changed: {tag} -> {new_tag}")
                    total_buttons_modified += 1
                    return new_tag
        return tag

    new_content = re.sub(r'<a\s+[^>]*>.*?</a>', replace_href, content, flags=re.IGNORECASE | re.DOTALL)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)

print(f"Total buttons modified: {total_buttons_modified}")

