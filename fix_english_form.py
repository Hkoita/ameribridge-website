import re

with open("english-program-september-2026.html", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace('name="Program" value="English Program"', 'name="program" value="English Program"')
content = content.replace('name="Session" value="September 2026"', 'name="session" value="September 2026"')
content = content.replace('name="Application type" value="Expression of Interest"', 'name="application_type" value="Expression of Interest"')
content = content.replace('name="Subject" value="New Interest — English Program September 2026"', 'name="_subject" value="New Application — English Program September 2026"')

# Privacy notice update
old_privacy = 'Your information will only be used to respond to your request and provide information about the AmeriBridge English Program.'
new_privacy = 'Your information will only be used to respond to your request, communicate about the program and organize next steps. <a href="privacy-policy.html" style="color: var(--ab-navy); text-decoration: underline;">Privacy Policy</a>'
content = content.replace(old_privacy, new_privacy)

with open("english-program-september-2026.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated english-program-september-2026.html")
