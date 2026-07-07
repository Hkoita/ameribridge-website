import os
import glob
import re

def update_html(html_path):
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Remove GTranslate wrapper & scripts
    content = re.sub(r'<!-- GTranslate Hidden Wrapper -->.*?<script src="https://cdn\.gtranslate\.net/widgets/latest/dropdown\.js" defer></script>\s*', '', content, flags=re.DOTALL)
    
    # Also remove any trailing empty lines left before </body>
    content = re.sub(r'\s+</body>', '\n</body>', content)

    # 2. Add i18next scripts
    i18n_scripts = """
    <!-- i18next Scripts -->
    <script src="https://unpkg.com/i18next@23.10.1/dist/umd/i18next.min.js"></script>
    <script src="https://unpkg.com/i18next-http-backend@2.5.0/i18nextHttpBackend.min.js"></script>
    <script src="js/i18n.js"></script>
"""
    if 'i18next.min.js' not in content:
        content = content.replace('</body>', i18n_scripts + '</body>')

    # 3. Add data-i18n attributes specifically to index.html (or globally for navbar/footer)
    replacements = {
        # Navbar
        '>Home</a>': ' data-i18n="nav.home">Home</a>',
        '>About Us</a>': ' data-i18n="nav.about">About Us</a>',
        '>Programs <i': ' data-i18n="nav.programs">Programs <i',
        '>Admissions <i': ' data-i18n="nav.admissions">Admissions <i',
        '>Online Student Life</a>': ' data-i18n="nav.onlineStudentLife">Online Student Life</a>',
        '>LMS Platform <i': ' data-i18n="nav.lmsPlatform">LMS Platform <i',
        '>Research</a>': ' data-i18n="nav.research">Research</a>',
        '>Contact</a>': ' data-i18n="nav.contact">Contact</a>',
        '>Student Login</a>': ' data-i18n="nav.studentLogin">Student Login</a>',
        '>Apply Now</a>': ' data-i18n="nav.apply">Apply Now</a>',
        
        # Mobile Button (keeping it intact but adding text)
        '>Language: EN / FR</a>': '>EN / FR</a>', # User wants just EN / FR
    }

    # If it's index.html, add more specific data-i18n
    if 'index.html' in html_path:
        index_replacements = {
            '<span class="hero-label">American Online University</span>': '<span class="hero-label" data-i18n="home.badge">American Online University</span>',
            '<h1>Study Without Borders.<br><span>Succeed Without Limits.</span></h1>': '<h1 data-i18n="home.hero.title">Study Without Borders.<br><span>Succeed Without Limits.</span></h1>',
            '<p>AmeriBridge University provides flexible, high-quality online education for ambitious students, professionals, and researchers worldwide.</p>': '<p data-i18n="home.hero.subtitle">AmeriBridge University provides flexible, high-quality online education for ambitious students, professionals, and researchers worldwide.</p>',
            '<a href="#programs" class="btn btn-outline">Explore Programs</a>': '<a href="#programs" class="btn btn-outline" data-i18n="home.hero.explore">Explore Programs</a>',
            
            '<p class="stat-label">Academic Credits</p>': '<p class="stat-label" data-i18n="home.stats.credits">Academic Credits</p>',
            '<p class="stat-label">LMS Access</p>': '<p class="stat-label" data-i18n="home.stats.online">LMS Access</p>',
            '<p class="stat-label">Health Programs</p>': '<p class="stat-label" data-i18n="home.stats.global">Health Programs</p>',
            
            '<h2>A digital university built for global learners</h2>': '<h2 data-i18n="home.why.title">A digital university built for global learners</h2>',
            '<p>AmeriBridge University combines academic structure, flexible online learning, and professional support to help students progress from application to graduation.</p>': '<p data-i18n="home.why.subtitle">AmeriBridge University combines academic structure, flexible online learning, and professional support to help students progress from application to graduation.</p>',
            
            '<h3>Flexible Online Learning</h3>': '<h3 data-i18n="home.why.flexible.title">Flexible Online Learning</h3>',
            '<p>Courses, videos, PDF resources, live sessions and assignments accessible anywhere.</p>': '<p data-i18n="home.why.flexible.text">Courses, videos, PDF resources, live sessions and assignments accessible anywhere.</p>',
            
            '<h3>Health Sciences Focus</h3>': '<h3 data-i18n="home.why.health.title">Health Sciences Focus</h3>',
            '<p>Programs designed around public health, research, microbiology, genetics and health leadership.</p>': '<p data-i18n="home.why.health.text">Programs designed around public health, research, microbiology, genetics and health leadership.</p>',
            
            '<h3>Structured Academic Pathway</h3>': '<h3 data-i18n="home.why.pathway.title">Structured Academic Pathway</h3>',
            '<p>Clear progression through programs, semesters, courses, credits and certificates.</p>': '<p data-i18n="home.why.pathway.text">Clear progression through programs, semesters, courses, credits and certificates.</p>',
            
            '<h3>Student Support</h3>': '<h3 data-i18n="home.why.support.title">Student Support</h3>',
            '<p>Admissions guidance, academic support, LMS access and bilingual assistance.</p>': '<p data-i18n="home.why.support.text">Admissions guidance, academic support, LMS access and bilingual assistance.</p>'
        }
        replacements.update(index_replacements)

    for k, v in replacements.items():
        if k in content and v not in content:
            content = content.replace(k, v)

    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {html_path}")

def main():
    directory = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/"
    for file_path in glob.glob(os.path.join(directory, "*.html")):
        update_html(file_path)

if __name__ == '__main__':
    main()
