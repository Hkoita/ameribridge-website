import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

# 1. Create Privacy Policy page
with open('about.html', 'r', encoding='utf-8') as f:
    about_content = f.read()

header_part = about_content[:about_content.find('</nav>') + 6]
footer_part = about_content[about_content.find('<footer>'):]

header_part = re.sub(r'<title>.*?</title>', '<title>Privacy Policy | AmeriBridge University</title>', header_part)
header_part = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Learn how AmeriBridge University collects, uses, protects and manages personal information submitted through its website and online forms.">', header_part)
header_part = header_part.replace('href="about.html" class="nav-link active"', 'href="about.html" class="nav-link"')

main_content = """
    <!-- LEGAL HERO -->
    <section class="section bg-light" style="padding: 120px 0 60px;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto; text-align: left;">
                <div class="badge" style="display: inline-flex; padding: 6px 12px; background: rgba(0,31,63,0.1); color: var(--ab-navy); border-radius: 20px; font-weight: 700; font-size: 0.8rem; margin-bottom: 20px;" data-i18n="privacy.badge">LEGAL</div>
                <h1 style="color: var(--ab-navy); font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 24px;" data-i18n="privacy.title">Privacy Policy</h1>
                <p style="color: var(--ab-muted); font-size: 1.1rem; margin-bottom: 16px;">
                    <strong data-i18n="privacy.effective_date">Effective Date: July 2026</strong><br>
                    <strong data-i18n="privacy.last_updated">Last Updated: July 2026</strong>
                </p>
                <p style="color: var(--ab-text); font-size: 1.2rem; line-height: 1.8;" data-i18n="privacy.intro_text">
                    AmeriBridge University respects your privacy and is committed to handling personal information responsibly. This Privacy Policy explains what information may be collected when you use our website, how it may be used, when it may be shared, and the choices available to you. This policy applies to the public AmeriBridge website and the forms accessible on it.
                </p>
            </div>
        </div>
    </section>

    <!-- PRIVACY CONTENT -->
    <section class="section" style="padding: 40px 0 80px;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto; color: var(--ab-text); line-height: 1.8; font-size: 1.05rem;">
                
                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s1.title">1. INFORMATION WE COLLECT</h2>
                
                <h3 style="color: var(--ab-navy); margin: 30px 0 15px; font-size: 1.25rem;" data-i18n="privacy.s1.sub1.title">Information provided directly by users</h3>
                <p data-i18n="privacy.s1.sub1.p1">We may collect information you voluntarily provide through our online forms, such as our Expression of Interest form. This may include:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="privacy.s1.sub1.li1">Full name</li>
                    <li data-i18n="privacy.s1.sub1.li2">Email address</li>
                    <li data-i18n="privacy.s1.sub1.li3">WhatsApp or phone number</li>
                    <li data-i18n="privacy.s1.sub1.li4">Country of residence</li>
                    <li data-i18n="privacy.s1.sub1.li5">Current English level</li>
                    <li data-i18n="privacy.s1.sub1.li6">Preferred class schedule</li>
                    <li data-i18n="privacy.s1.sub1.li7">Learning goals</li>
                    <li data-i18n="privacy.s1.sub1.li8">Motivation or message</li>
                    <li data-i18n="privacy.s1.sub1.li9">Program and session of interest</li>
                    <li data-i18n="privacy.s1.sub1.li10">Consent to be contacted</li>
                    <li data-i18n="privacy.s1.sub1.li11">Any other information voluntarily provided in free-text fields</li>
                </ul>
                <p data-i18n="privacy.s1.sub1.p2">Please note that the current form is an expression of interest and does not constitute a final admission application.</p>

                <h3 style="color: var(--ab-navy); margin: 30px 0 15px; font-size: 1.25rem;" data-i18n="privacy.s1.sub2.title">Information collected automatically</h3>
                <p data-i18n="privacy.s1.sub2.p1">When you visit our website, certain technical information may be collected automatically by our hosting providers and technical infrastructure to ensure the security and proper functioning of the site. This may include:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="privacy.s1.sub2.li1">IP address</li>
                    <li data-i18n="privacy.s1.sub2.li2">Browser type and version</li>
                    <li data-i18n="privacy.s1.sub2.li3">Device type</li>
                    <li data-i18n="privacy.s1.sub2.li4">Operating system</li>
                    <li data-i18n="privacy.s1.sub2.li5">Date and time of access</li>
                    <li data-i18n="privacy.s1.sub2.li6">Pages visited</li>
                    <li data-i18n="privacy.s1.sub2.li7">Referring page</li>
                    <li data-i18n="privacy.s1.sub2.li8">Technical logs necessary for security and operation</li>
                </ul>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s2.title">2. HOW WE USE INFORMATION</h2>
                <p data-i18n="privacy.s2.p1">The information we collect may be used to:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="privacy.s2.li1">Respond to your requests and inquiries</li>
                    <li data-i18n="privacy.s2.li2">Provide information about the English program or other academic offerings</li>
                    <li data-i18n="privacy.s2.li3">Contact individuals who have expressed interest in our programs</li>
                    <li data-i18n="privacy.s2.li4">Provide support and guidance</li>
                    <li data-i18n="privacy.s2.li5">Improve the functioning and experience of our website</li>
                    <li data-i18n="privacy.s2.li6">Protect the website against abuse, spam, or fraudulent activities</li>
                    <li data-i18n="privacy.s2.li7">Comply with applicable legal obligations</li>
                    <li data-i18n="privacy.s2.li8">Maintain a record of consents and communications where necessary</li>
                </ul>
                <p><strong data-i18n="privacy.s2.p2">AmeriBridge University does not sell personal information.</strong></p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s3.title">3. EXPRESSION OF INTEREST FORM</h2>
                <p data-i18n="privacy.s3.p1">When you submit the expression of interest form for the September 2026 English program:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="privacy.s3.li1">The information is used to evaluate your request and respond appropriately.</li>
                    <li data-i18n="privacy.s3.li2">The AmeriBridge team may contact you via email, phone, or WhatsApp.</li>
                    <li data-i18n="privacy.s3.li3">Submitting the form does not guarantee admission.</li>
                    <li data-i18n="privacy.s3.li4">No banking or payment information is requested.</li>
                    <li data-i18n="privacy.s3.li5">No passwords are requested.</li>
                    <li data-i18n="privacy.s3.li6">No identity documents are required at this stage.</li>
                    <li data-i18n="privacy.s3.li7">Please do not include highly sensitive personal information in free-text fields.</li>
                </ul>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s4.title">4. SERVICE PROVIDERS AND THIRD PARTIES</h2>
                <p data-i18n="privacy.s4.p1">We may use third-party service providers to operate website features and process form submissions. These providers process information on our behalf or according to their own applicable terms and privacy policies.</p>
                <p data-i18n="privacy.s4.p2">Currently, our website utilizes:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="privacy.s4.li1"><strong>Formspree</strong> to securely transmit and process form submissions.</li>
                    <li data-i18n="privacy.s4.li2">A web hosting provider for serving the website securely.</li>
                </ul>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s5.title">5. COOKIES AND SIMILAR TECHNOLOGIES</h2>
                <p data-i18n="privacy.s5.p1">Our website uses local storage (localStorage) exclusively to remember your preferred language selection (e.g., English or French) to improve your browsing experience. We do not place tracking, advertising, or non-essential analytical cookies. However, third-party services integrated into the site may employ their own technologies in accordance with their privacy policies.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s6.title">6. HOW WE SHARE INFORMATION</h2>
                <p data-i18n="privacy.s6.p1">We may share information only when necessary with:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="privacy.s6.li1">Authorized members of the AmeriBridge team.</li>
                    <li data-i18n="privacy.s6.li2">Technical service providers assisting in the operation of the website.</li>
                    <li data-i18n="privacy.s6.li3">Competent authorities or bodies when required by law.</li>
                    <li data-i18n="privacy.s6.li4">Professional advisors if necessary.</li>
                </ul>
                <p data-i18n="privacy.s6.p2">We do not sell or rent personal information to third parties for advertising purposes.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s7.title">7. DATA RETENTION</h2>
                <p data-i18n="privacy.s7.p1">We retain personal information only for as long as reasonably necessary to respond to requests, manage program interest, maintain appropriate records, comply with applicable obligations, and protect our legitimate interests. Data may be deleted or anonymized when it is no longer necessary, subject to applicable obligations.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s8.title">8. DATA SECURITY</h2>
                <p data-i18n="privacy.s8.p1">AmeriBridge takes reasonable administrative and technical measures designed to protect personal information. However, no method of transmission or electronic storage can be guaranteed to be completely secure.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s9.title">9. INTERNATIONAL USERS AND DATA TRANSFERS</h2>
                <p data-i18n="privacy.s9.p1">As our website may be accessed internationally, information may be processed in the United States or other countries where our service providers operate. Data protection rules may differ depending on the country.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s10.title">10. PRIVACY RIGHTS AND REQUESTS</h2>
                <p data-i18n="privacy.s10.p1">Depending on your location and applicable law, you may have the right to:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="privacy.s10.li1">Request access to your data.</li>
                    <li data-i18n="privacy.s10.li2">Request correction of inaccuracies.</li>
                    <li data-i18n="privacy.s10.li3">Request deletion.</li>
                    <li data-i18n="privacy.s10.li4">Request a copy of your data.</li>
                    <li data-i18n="privacy.s10.li5">Withdraw consent for future communications.</li>
                    <li data-i18n="privacy.s10.li6">Object to certain processing where permitted by law.</li>
                    <li data-i18n="privacy.s10.li7">File a complaint with a competent authority.</li>
                </ul>
                <p data-i18n="privacy.s10.p2">These rights may depend on jurisdiction and be subject to legal exceptions. To exercise a request, please email us at <a href="mailto:contact@ameribridge-univ.org" style="color: var(--ab-teal); text-decoration: underline;">contact@ameribridge-univ.org</a>. We may request reasonable information to verify the identity of the requester.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s11.title">11. DELAWARE PRIVACY NOTICE</h2>
                <p data-i18n="privacy.s11.p1">Residents of Delaware may have additional privacy rights under applicable state law. Where such law applies, requests may be submitted using the contact information provided below.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s12.title">12. CHILDREN’S PRIVACY</h2>
                <p data-i18n="privacy.s12.p1">Our website is not directed to children under the age of 13, and we do not knowingly seek to collect personal information from children under 13 through the expression-of-interest form. If a parent or guardian believes a child has transmitted information, they may contact us.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s13.title">13. EXTERNAL LINKS</h2>
                <p data-i18n="privacy.s13.p1">The website may contain links to other sites. AmeriBridge is not responsible for their privacy policies, and we invite users to consult the policies of external sites.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s14.title">14. CHANGES TO THIS POLICY</h2>
                <p data-i18n="privacy.s14.p1">AmeriBridge may update this policy. The "Last Updated" date will be modified when a new version is published.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="privacy.s15.title">15. CONTACT US</h2>
                <p data-i18n="privacy.s15.p1"><strong>AmeriBridge University</strong><br>
                1201 North Market Street<br>
                Suite 111-P25<br>
                Wilmington, DE 19801<br>
                United States</p>
                <p>
                    <strong data-i18n="privacy.s15.email">Email:</strong> <a href="mailto:contact@ameribridge-univ.org" style="color: var(--ab-teal); text-decoration: underline;">contact@ameribridge-univ.org</a><br>
                    <strong data-i18n="privacy.s15.phone">Phone:</strong> <a href="tel:+13022980019" style="color: var(--ab-teal); text-decoration: underline;">(302) 298-0019</a>
                </p>

                <div style="margin-top: 60px; text-align: center;">
                    <a href="index.html" class="btn btn-outline" data-i18n="privacy.back">Back to Home</a>
                </div>
            </div>
        </div>
    </section>
"""

full_content = header_part + main_content + footer_part

with open('privacy-policy.html', 'w', encoding='utf-8') as f:
    f.write(full_content)

print("Created privacy-policy.html")

# 2. Add translation strings to js/i18n.js
# We need to insert a 'privacy' block in en and fr translation files.
# The user uses js/i18n.js for translations. Let's write a python script to modify it safely.
