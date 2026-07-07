import os
import re

# 1. Create terms-of-use.html based on privacy-policy.html
with open('privacy-policy.html', 'r', encoding='utf-8') as f:
    privacy_content = f.read()

header_part = privacy_content[:privacy_content.find('<main>')]
footer_part = privacy_content[privacy_content.find('</main>') + 7:]

# Modify title and meta description
header_part = re.sub(r'<title>.*?</title>', '<title>Terms of Use | AmeriBridge University</title>', header_part)
header_part = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Review the terms governing access to and use of the AmeriBridge University website, online forms, program information and related services.">', header_part)

main_content = """<main>
    <!-- LEGAL HERO -->
    <section class="section bg-light" style="padding: 120px 0 60px;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto; text-align: left;">
                <div class="badge" style="display: inline-flex; padding: 6px 12px; background: rgba(0,31,63,0.1); color: var(--ab-navy); border-radius: 20px; font-weight: 700; font-size: 0.8rem; margin-bottom: 20px;" data-i18n="terms.badge">LEGAL</div>
                <h1 style="color: var(--ab-navy); font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 24px;" data-i18n="terms.title">Terms of Use</h1>
                <p style="color: var(--ab-muted); font-size: 1.1rem; margin-bottom: 16px;">
                    <strong data-i18n="terms.effective_date">Effective Date: July 2026</strong><br>
                    <strong data-i18n="terms.last_updated">Last Updated: July 2026</strong>
                </p>
                <p style="color: var(--ab-text); font-size: 1.2rem; line-height: 1.8;" data-i18n="terms.intro_text">
                    By accessing or using the AmeriBridge University website, you agree to comply with these Terms of Use. If you do not agree with these terms, you should not use the website. These conditions apply only to the public website and its accessible features.
                </p>
            </div>
        </div>
    </section>

    <!-- TERMS CONTENT -->
    <section class="section" style="padding: 40px 0 80px;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto; color: var(--ab-text); line-height: 1.8; font-size: 1.05rem;">
                
                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s1.title">1. ACCEPTANCE OF THESE TERMS</h2>
                <p data-i18n="terms.s1.p1">By accessing or using the AmeriBridge University website, you agree to comply with these Terms of Use. If you do not agree with these terms, you should not use the website. These terms govern only the public website and the features provided herein.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s2.title">2. ABOUT AMERIBRIDGE UNIVERSITY</h2>
                <p data-i18n="terms.s2.p1">AmeriBridge University is an institution developing and offering online education and training programs. Certain programs, accreditations, or authorizations may be in development or subject to official confirmation. Any future programs or services are presented for informational purposes until officially launched.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s3.title">3. WEBSITE PURPOSE</h2>
                <p data-i18n="terms.s3.p1">The website provides:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="terms.s3.li1">Information about AmeriBridge</li>
                    <li data-i18n="terms.s3.li2">Information about academic programs</li>
                    <li data-i18n="terms.s3.li3">Admissions-related information</li>
                    <li data-i18n="terms.s3.li4">Information on the English program</li>
                    <li data-i18n="terms.s3.li5">An expression of interest form</li>
                    <li data-i18n="terms.s3.li6">Methods to contact AmeriBridge</li>
                    <li data-i18n="terms.s3.li7">Links to a public LMS or other services</li>
                </ul>
                <p data-i18n="terms.s3.p2">Information may be modified, supplemented, or removed at any time.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s4.title">4. INFORMATIONAL PURPOSE ONLY</h2>
                <p data-i18n="terms.s4.p1">The general content of this site is provided for informational purposes only. The information does not always constitute a definitive contractual offer. Programs, schedules, conditions, fees, and terms may evolve. The final applicable terms are those officially communicated by AmeriBridge. Users should seek confirmation in case of doubt.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s5.title">5. EXPRESSION OF INTEREST AND APPLICATION FORMS</h2>
                <p data-i18n="terms.s5.p1">Regarding our forms, including the English program form:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="terms.s5.li1">The form constitutes an expression of interest or pre-registration.</li>
                    <li data-i18n="terms.s5.li2">Its submission does not guarantee admission.</li>
                    <li data-i18n="terms.s5.li3">AmeriBridge may contact you by email, phone, or WhatsApp.</li>
                    <li data-i18n="terms.s5.li4">The information provided must be accurate.</li>
                    <li data-i18n="terms.s5.li5">Users must not send misleading data or data belonging to another person.</li>
                    <li data-i18n="terms.s5.li6">Users must not transmit unrequested sensitive data.</li>
                    <li data-i18n="terms.s5.li7">No spot in any program is guaranteed simply by submitting the form.</li>
                </ul>
                <p data-i18n="terms.s5.p2">Final admission may require additional steps and validations communicated subsequently.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s6.title">6. ELIGIBILITY</h2>
                <p data-i18n="terms.s6.p1">Users must be capable of providing valid information and understanding the scope of their request. Users under the age of legal majority in their place of residence should obtain the involvement or consent of a parent or legal guardian where required.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s7.title">7. USER RESPONSIBILITIES</h2>
                <p data-i18n="terms.s7.p1">The user agrees to:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="terms.s7.li1">Provide accurate information.</li>
                    <li data-i18n="terms.s7.li2">Use the website legally.</li>
                    <li data-i18n="terms.s7.li3">Not impersonate another person.</li>
                    <li data-i18n="terms.s7.li4">Not send misleading content.</li>
                    <li data-i18n="terms.s7.li5">Not attempt to disrupt the website.</li>
                    <li data-i18n="terms.s7.li6">Not bypass security measures.</li>
                    <li data-i18n="terms.s7.li7">Not use the forms for spam.</li>
                    <li data-i18n="terms.s7.li8">Not introduce malicious code.</li>
                    <li data-i18n="terms.s7.li9">Not collect data of other users.</li>
                    <li data-i18n="terms.s7.li10">Not use the website for fraudulent purposes.</li>
                </ul>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s8.title">8. PROHIBITED USES</h2>
                <p data-i18n="terms.s8.p1">Prohibited uses include:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="terms.s8.li1">Unauthorized access</li>
                    <li data-i18n="terms.s8.li2">Hacking attempts</li>
                    <li data-i18n="terms.s8.li3">Spamming</li>
                    <li data-i18n="terms.s8.li4">Fraud</li>
                    <li data-i18n="terms.s8.li5">Identity theft</li>
                    <li data-i18n="terms.s8.li6">Abusive automated usage</li>
                    <li data-i18n="terms.s8.li7">Mass content scraping</li>
                    <li data-i18n="terms.s8.li8">Infringing on the rights of others</li>
                    <li data-i18n="terms.s8.li9">Distribution of malicious software</li>
                    <li data-i18n="terms.s8.li10">Disrupting the functioning of the website</li>
                </ul>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s9.title">9. INTELLECTUAL PROPERTY</h2>
                <p data-i18n="terms.s9.p1">Elements of the site may belong to AmeriBridge or be used under license. This includes:</p>
                <ul style="margin-left: 20px; margin-bottom: 20px; list-style-type: disc;">
                    <li data-i18n="terms.s9.li1">Logos and the AmeriBridge name</li>
                    <li data-i18n="terms.s9.li2">Texts and design</li>
                    <li data-i18n="terms.s9.li3">Images and graphic elements</li>
                    <li data-i18n="terms.s9.li4">Educational content, videos, and documents</li>
                    <li data-i18n="terms.s9.li5">Interfaces</li>
                </ul>
                <p data-i18n="terms.s9.p2">Users may consult the content for personal and non-commercial use. Reproduction, modification, or commercial use without authorization is prohibited, subject to rights permitted by law.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s10.title">10. TRADEMARKS</h2>
                <p data-i18n="terms.s10.p1">The name, logo, and distinctive AmeriBridge signs must not be used without prior authorization.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s11.title">11. PROGRAM INFORMATION</h2>
                <p data-i18n="terms.s11.p1">Program descriptions, scheduled dates, and teaching modalities may be updated. Certain programs may be announced as "Coming Soon." AmeriBridge does not guarantee a launch date, admission, certification, diploma, employment, academic equivalence, credit transfer, or professional recognition unless expressly confirmed in official documents.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s12.title">12. NO GUARANTEE OF ADMISSION OR OUTCOME</h2>
                <p data-i18n="terms.s12.p1">The use of the website or the submission of a form does not guarantee admission or a spot in a program. Participation in a program does not guarantee employment. AmeriBridge does not guarantee any particular academic or professional outcome; results depend notably on the student's participation and work.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s13.title">13. FEES AND PAYMENTS</h2>
                <p data-i18n="terms.s13.p1">The public website does not currently process tuition or enrollment payments unless expressly stated on a specific official page. Fees, payment methods, and refund policies will be communicated in separate documents when applicable.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s14.title">14. THIRD-PARTY SERVICES</h2>
                <p data-i18n="terms.s14.p1">Certain functions may depend on third-party providers, such as Formspree for transmitting forms and our website hosting provider. These providers may have their own terms and privacy policies.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s15.title">15. EXTERNAL LINKS</h2>
                <p data-i18n="terms.s15.p1">The website may contain links to third-party sites. AmeriBridge does not necessarily control these sites, does not guarantee their content, and recommends users review their respective terms and policies.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s16.title">16. LMS AND STUDENT ACCESS</h2>
                <p data-i18n="terms.s16.p1">Where the website links to an LMS or Student Login platform, access may be restricted to authorized users. Credentials must remain confidential, and the user is responsible for their account usage. Additional terms may apply to the LMS, and access must not be shared.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s17.title">17. WEBSITE AVAILABILITY</h2>
                <p data-i18n="terms.s17.p1">AmeriBridge seeks to maintain website availability but it may be temporarily unavailable due to maintenance, updates, technical incidents, or causes beyond its control. We do not guarantee permanent or error-free availability.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s18.title">18. WEBSITE CHANGES</h2>
                <p data-i18n="terms.s18.p1">AmeriBridge may modify content, add or remove pages, correct errors, update programs, or change certain functionalities. Significant changes to these terms will be reflected by the "Last Updated" date.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s19.title">19. DISCLAIMER</h2>
                <p data-i18n="terms.s19.p1">AmeriBridge makes reasonable efforts to provide accurate and current information. However, the website may contain errors, omissions or information that becomes outdated.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s20.title">20. LIMITATION OF LIABILITY</h2>
                <p data-i18n="terms.s20.p1">To the extent permitted by applicable law, AmeriBridge shall not be liable for indirect losses resulting solely from the use or inability to use the website. This does not exclude liability for fraud, willful misconduct, or liabilities that cannot be legally excluded.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s21.title">21. INDEMNIFICATION</h2>
                <p data-i18n="terms.s21.p1">Users may be required to indemnify AmeriBridge against claims resulting from their illegal use of the website or a serious breach of these Terms of Use.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s22.title">22. PRIVACY</h2>
                <p data-i18n="terms.s22.p1">Please review our <a href="privacy-policy.html" style="color: var(--ab-teal); text-decoration: underline;">Privacy Policy</a> to understand how personal information is collected, used and managed.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s23.title">23. GOVERNING LAW</h2>
                <p data-i18n="terms.s23.p1">These Terms are governed by the laws applicable in the State of Delaware, United States, without limiting any mandatory rights available to users under applicable law.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s24.title">24. DISPUTE RESOLUTION</h2>
                <p data-i18n="terms.s24.p1">Before initiating formal proceedings, users are encouraged to contact AmeriBridge so that the matter may be reviewed and, where possible, resolved informally.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s25.title">25. SEVERABILITY</h2>
                <p data-i18n="terms.s25.p1">If any provision is deemed invalid, the remaining provisions will continue in effect to the extent permitted by law.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s26.title">26. NO WAIVER</h2>
                <p data-i18n="terms.s26.p1">The failure to immediately enforce any provision does not necessarily constitute a waiver of that provision.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s27.title">27. ENTIRE AGREEMENT</h2>
                <p data-i18n="terms.s27.p1">These terms govern the use of the public website but do not replace enrollment agreements, academic regulations, or specific terms that may be communicated separately.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s28.title">28. CHANGES TO THESE TERMS</h2>
                <p data-i18n="terms.s28.p1">AmeriBridge may update these conditions. The "Last Updated" date will be updated accordingly. Continued use of the website after publication may be subject to the updated version, and users are encouraged to review this page regularly.</p>

                <h2 style="color: var(--ab-navy); margin: 40px 0 20px; font-size: 1.5rem;" data-i18n="terms.s29.title">29. CONTACT US</h2>
                <p data-i18n="terms.s29.p1"><strong>AmeriBridge University</strong><br>
                1201 North Market Street<br>
                Suite 111-P25<br>
                Wilmington, DE 19801<br>
                United States</p>
                <p>
                    <strong data-i18n="terms.s29.email">Email:</strong> <a href="mailto:contact@ameribridge-univ.org" style="color: var(--ab-teal); text-decoration: underline;">contact@ameribridge-univ.org</a><br>
                    <strong data-i18n="terms.s29.phone">Phone:</strong> <a href="tel:+13022980019" style="color: var(--ab-teal); text-decoration: underline;">(302) 298-0019</a>
                </p>

                <div style="margin-top: 60px; text-align: center;">
                    <a href="index.html" class="btn btn-outline" data-i18n="terms.back">Back to Home</a>
                </div>
            </div>
        </div>
    </section>
</main>"""

with open('terms-of-use.html', 'w', encoding='utf-8') as f:
    f.write(header_part + main_content + footer_part)

print("Created terms-of-use.html")
