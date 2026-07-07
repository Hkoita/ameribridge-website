import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
search_texts = [
    'View All Programs', 'View Programs', 'Explore Programs', 'See All Programs',
    'Voir tous les programmes', 'Voir les programmes', 'Découvrir les programmes'
]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    a_tags = re.finditer(r'<a\s+[^>]*>.*?</a>', content, flags=re.IGNORECASE | re.DOTALL)
    for match in a_tags:
        tag = match.group(0)
        inner_text = re.sub(r'<[^>]*>', '', tag).strip()
        
        is_target = False
        for t in search_texts:
            if inner_text.lower() == t.lower():
                is_target = True
                break
                
        # Also check common data-i18n keys for view programs, if any (e.g. data-i18n="home.hero.btnExplore")
        if 'data-i18n="home.hero.btnExplore"' in tag or 'data-i18n="programs.btnView"' in tag or 'data-i18n="home.programs.btnViewAll"' in tag:
            is_target = True
            
        if is_target:
            print(f"Found in {file}: {tag[:100]}")

