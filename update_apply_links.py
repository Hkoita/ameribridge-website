import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
apply_texts = ['Apply', 'Apply Now', 'Apply Today', 'Start Application', 'Submit Application', 'Register', 'Register Now', 'Enroll Now', 'Postuler', 'S\'inscrire', 'Commencer la candidature']
# also check data-i18n="nav.apply" or similar

found_links = []

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # find all <a> tags
    a_tags = re.finditer(r'<a\s+[^>]*>.*?</a>', content, flags=re.IGNORECASE | re.DOTALL)
    for match in a_tags:
        tag = match.group(0)
        # check if it's an apply button
        is_apply = False
        
        # Check text inside tag (ignoring HTML comments or child tags)
        inner_text = re.sub(r'<[^>]*>', '', tag).strip()
        
        if any(inner_text.lower() == text.lower() or inner_text.lower() == text.lower() + " online" for text in apply_texts):
            is_apply = True
        
        # Check data-i18n attribute
        if 'data-i18n="nav.apply"' in tag or 'data-i18n="home.hero.btnApply"' in tag or 'data-i18n="programs.btnApply"' in tag:
            is_apply = True
            
        if is_apply:
            # Extract current href
            href_match = re.search(r'href=(["\'])(.*?)\1', tag)
            if href_match:
                current_href = href_match.group(2)
                # Ignore if it's already the target and not escaped weirdly
                # But wait, we want to change them all to english-program-september-2026.html#interest-form
                found_links.append({
                    'file': file,
                    'current_href': current_href,
                    'tag': tag
                })

for item in found_links:
    print(f"{item['file']}: {item['current_href']} -> {item['tag'][:60]}...")

