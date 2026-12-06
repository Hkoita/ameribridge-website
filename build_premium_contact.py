import os
import re

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Contact Us | AmeriBridge University</title>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@600;700;800&display=swap" rel="stylesheet">
    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- CSS -->
    <link rel="stylesheet" href="css/styles.css">
</head>
<body>

    <!-- Navbar -->
    <nav class="navbar">
        <div class="container">
            <a href="index.html" class="logo">
                <img src="images/Logo Horizontal AmeriBridge University.png" alt="AmeriBridge University">
            </a>
            
            <ul class="nav-links">
                <li class="nav-item"><a href="index.html" class="nav-link" data-i18n="nav.home">Home</a></li>
                <li class="nav-item"><a href="about.html" class="nav-link" data-i18n="nav.about">About Us</a></li>
                <li class="nav-item">
                    <a href="programs.html" class="nav-link" data-i18n="nav.programs">Programs <i class="fas fa-chevron-down"></i></a>
                    <div class="dropdown">
                        <a href="programs.html#graduate" class="dropdown-link">Master Programs</a>
                        <a href="programs.html#doctoral" class="dropdown-link">PhD in Health Sciences</a>
                        <a href="programs.html#certificates" class="dropdown-link">Courses / Professional Certificates</a>
                    </div>
                </li>
                <li class="nav-item">
                    <a href="admissions.html" class="nav-link" data-i18n="nav.admissions">Admissions <i class="fas fa-chevron-down"></i></a>
                    <div class="dropdown">
                        <a href="admissions.html#overview" class="dropdown-link">Admission Process</a>
                        <a href="admissions.html#requirements" class="dropdown-link">Requirements</a>
                        <a href="admissions.html#tuition" class="dropdown-link">Tuition & Fees</a>
                        <a href="admissions.html#apply" class="dropdown-link">Apply Online</a>
                        <a href="admissions.html#faq" class="dropdown-link">FAQ</a>
                    </div>
                </li>
                <li class="nav-item"><a href="index.html#student-life" class="nav-link" data-i18n="nav.onlineStudentLife">Online Student Life</a></li>
                <li class="nav-item">
                    <a href="index.html#lms" class="nav-link" data-i18n="nav.lmsPlatform">LMS Platform <i class="fas fa-chevron-down"></i></a>
                    <div class="dropdown">
                        <a href="#" class="dropdown-link">Student Dashboard</a>
                        <a href="#" class="dropdown-link">Online Courses</a>
                        <a href="#" class="dropdown-link">Assignments & Exams</a>
                        <a href="#" class="dropdown-link">Grades & Certificates</a>
                        <a href="#" class="dropdown-link">Payments & Invoices</a>
                    </div>
                </li>
                <li class="nav-item"><a href="index.html#research" class="nav-link" data-i18n="nav.research">Research</a></li>
                <li class="nav-item"><a href="contact.html" class="nav-link" data-i18n="nav.contact">Contact</a></li>
                <!-- Mobile Only Actions -->
                <li class="nav-item mobile-only"><a href="#" class="nav-link" data-i18n="nav.studentLogin">Student Login</a></li>
                <li class="nav-item mobile-only"><a href="#" class="nav-link lang-switch">Language: EN / FR</a></li>
                <li class="nav-item mobile-only" style="padding: 20px 0;">
                    <a href="admissions.html#apply" class="btn btn-primary" style="width: 100%;" data-i18n="nav.apply">Apply Now</a>
                </li>
            </ul>

            <div class="nav-actions">
                <a href="#" class="lang-switch">EN / FR</a>
                <a href="#" class="nav-link" data-i18n="nav.studentLogin">Student Login</a>
                <a href="admissions.html#apply" class="btn btn-primary" data-i18n="nav.apply">Apply Now</a>
                <div class="mobile-toggle">
                    <i class="fas fa-bars"></i>
                </div>
            </div>
        </div>
    </nav>

    <!-- SECTION 1: Hero Contact Premium -->
    <header class="contact-hero-premium">
        <div class="container">
            <div class="contact-hero-grid">
                <div class="contact-hero-text">
                    <span class="hero-badge" data-i18n="contact.hero.badge">CONTACT AMERIBRIDGE</span>
                    <h1 data-i18n="contact.hero.title">Contact AmeriBridge University</h1>
                    <p data-i18n="contact.hero.subtitle">Have a question about admissions, programs, online learning or student support? Our team is here to guide you.</p>
                </div>
                <div class="contact-hero-visual">
                    <img src="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80" alt="Students collaborating">
                    <div class="floating-cards">
                        <div class="floating-card c1" data-i18n="contact.hero.float1">Admissions Support</div>
                        <div class="floating-card c2" data-i18n="contact.hero.float2">Online Student Support</div>
                        <div class="floating-card c3" data-i18n="contact.hero.float3">International Guidance</div>
                    </div>
                </div>
            </div>
        </div>
    </header>

    <!-- SECTION 2: Contact Cards -->
    <section class="contact-cards-section section bg-light">
        <div class="container">
            <div class="contact-cards-grid">
                
                <div class="contact-card-item">
                    <div class="cc-icon"><i class="fas fa-file-signature"></i></div>
                    <h3 data-i18n="contact.cards.admissions.title">Admissions Office</h3>
                    <p data-i18n="contact.cards.admissions.text">Questions about applications, requirements and program enrollment.</p>
                    <a href="mailto:admissions@ameribridge-university.com" class="cc-link">admissions@ameribridge-university.com</a>
                </div>

                <div class="contact-card-item">
                    <div class="cc-icon"><i class="fas fa-headset"></i></div>
                    <h3 data-i18n="contact.cards.support.title">Student Support</h3>
                    <p data-i18n="contact.cards.support.text">Help with LMS access, courses, certificates and academic guidance.</p>
                    <a href="mailto:support@ameribridge-university.com" class="cc-link">support@ameribridge-university.com</a>
                </div>

                <div class="contact-card-item">
                    <div class="cc-icon"><i class="fas fa-graduation-cap"></i></div>
                    <h3 data-i18n="contact.cards.programs.title">Academic Programs</h3>
                    <p data-i18n="contact.cards.programs.text">Information about Master’s, PhD and Courses / Professional Certificates.</p>
                    <a href="mailto:programs@ameribridge-university.com" class="cc-link">programs@ameribridge-university.com</a>
                </div>

                <div class="contact-card-item">
                    <div class="cc-icon"><i class="fas fa-envelope-open-text"></i></div>
                    <h3 data-i18n="contact.cards.general.title">General Inquiries</h3>
                    <p data-i18n="contact.cards.general.text">For partnerships, institutional requests and general questions.</p>
                    <a href="mailto:contact@ameribridge-university.com" class="cc-link">contact@ameribridge-university.com</a>
                </div>

            </div>
        </div>
    </section>

    <!-- SECTION 3: Contact Form & Info -->
    <section class="contact-form-section section">
        <div class="container">
            <div class="contact-form-layout">
                
                <div class="form-column">
                    <h2 data-i18n="contact.form.title">Send us a message</h2>
                    <p class="form-intro" data-i18n="contact.form.subtitle">Complete the form and our team will get back to you as soon as possible.</p>
                    
                    <form class="premium-form" action="#" method="POST" onsubmit="event.preventDefault();">
                        <div class="form-row">
                            <div class="form-group">
                                <label for="name" data-i18n="contact.form.name">Full Name</label>
                                <input type="text" id="name" required placeholder="John Doe">
                            </div>
                            <div class="form-group">
                                <label for="email" data-i18n="contact.form.email">Email Address</label>
                                <input type="email" id="email" required placeholder="john@example.com">
                            </div>
                        </div>
                        
                        <div class="form-row">
                            <div class="form-group">
                                <label for="phone" data-i18n="contact.form.phone">Phone Number (Optional)</label>
                                <input type="tel" id="phone" placeholder="+1 (000) 000-0000">
                            </div>
                            <div class="form-group">
                                <label for="interest" data-i18n="contact.form.interest">I am interested in</label>
                                <select id="interest" required>
                                    <option value="" disabled selected data-i18n="contact.form.interestSelect">Select an option</option>
                                    <option value="admissions" data-i18n="contact.form.optAdmissions">Admissions</option>
                                    <option value="master" data-i18n="contact.form.optMaster">Master's Programs</option>
                                    <option value="phd" data-i18n="contact.form.optPhd">PhD Program</option>
                                    <option value="certificates" data-i18n="contact.form.optCert">Courses / Professional Certificates</option>
                                    <option value="lms" data-i18n="contact.form.optLms">LMS Access</option>
                                    <option value="partnership" data-i18n="contact.form.optPartnership">Partnership</option>
                                    <option value="other" data-i18n="contact.form.optOther">Other</option>
                                </select>
                            </div>
                        </div>

                        <div class="form-group">
                            <label for="subject" data-i18n="contact.form.subject">Subject</label>
                            <input type="text" id="subject" required placeholder="How can we help?">
                        </div>

                        <div class="form-group">
                            <label for="message" data-i18n="contact.form.message">Message</label>
                            <textarea id="message" rows="5" required placeholder="Your message here..."></textarea>
                        </div>
                        
                        <button type="submit" class="btn btn-primary btn-large" data-i18n="contact.form.submit">Send Message</button>
                    </form>
                </div>

                <div class="info-column">
                    <div class="info-card-premium">
                        <h3 data-i18n="contact.info.title">Contact Information</h3>
                        
                        <div class="info-line">
                            <div class="info-icon"><i class="fas fa-envelope"></i></div>
                            <div>
                                <span class="info-label" data-i18n="contact.info.emailLabel">Email</span>
                                <span class="info-val">contact@ameribridge-university.com</span>
                            </div>
                        </div>
                        
                        <div class="info-line">
                            <div class="info-icon"><i class="fas fa-phone"></i></div>
                            <div>
                                <span class="info-label" data-i18n="contact.info.phoneLabel">Phone</span>
                                <span class="info-val">+1 (000) 000-0000</span>
                            </div>
                        </div>
                        
                        <div class="info-line">
                            <div class="info-icon"><i class="fas fa-map-marker-alt"></i></div>
                            <div>
                                <span class="info-label" data-i18n="contact.info.locationLabel">Location</span>
                                <span class="info-val" data-i18n="contact.info.locationVal">Online University — United States</span>
                            </div>
                        </div>

                        <div class="info-line">
                            <div class="info-icon"><i class="fas fa-clock"></i></div>
                            <div>
                                <span class="info-label" data-i18n="contact.info.hoursLabel">Office Hours</span>
                                <span class="info-val" data-i18n="contact.info.hoursVal">Monday to Friday</span>
                            </div>
                        </div>

                        <div class="info-line">
                            <div class="info-icon"><i class="fas fa-reply"></i></div>
                            <div>
                                <span class="info-label" data-i18n="contact.info.responseLabel">Response Time</span>
                                <span class="info-val" data-i18n="contact.info.responseVal">Within 24–48 hours</span>
                            </div>
                        </div>

                        <div class="info-note">
                            <i class="fas fa-globe-americas"></i>
                            <p data-i18n="contact.info.note">AmeriBridge University operates online and supports learners internationally.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- SECTION 4: FAQ Courte -->
    <section class="contact-faq-section section bg-light">
        <div class="container">
            <h2 class="text-center" style="margin-bottom: 40px; color: var(--ab-navy);" data-i18n="contact.faq.title">Frequently Asked Questions</h2>
            <div class="faq-grid-mini">
                
                <div class="faq-card-mini">
                    <h4 data-i18n="contact.faq.q1">1. How can I apply to AmeriBridge University?</h4>
                    <p data-i18n="contact.faq.a1">You can start your application online through the admissions page.</p>
                </div>
                
                <div class="faq-card-mini">
                    <h4 data-i18n="contact.faq.q2">2. Can international students apply?</h4>
                    <p data-i18n="contact.faq.a2">Yes, AmeriBridge is designed for online international learners.</p>
                </div>

                <div class="faq-card-mini">
                    <h4 data-i18n="contact.faq.q3">3. How do I access the LMS?</h4>
                    <p data-i18n="contact.faq.a3">LMS access is provided after admission and payment validation.</p>
                </div>

                <div class="faq-card-mini">
                    <h4 data-i18n="contact.faq.q4">4. Who should I contact for certificate courses?</h4>
                    <p data-i18n="contact.faq.a4">Use the contact form and select Courses / Professional Certificates.</p>
                </div>

            </div>
        </div>
    </section>

    <!-- SECTION 5: CTA Final -->
    <section class="contact-cta-section">
        <div class="container">
            <div class="cta-banner-premium">
                <h2 data-i18n="contact.cta.title">Ready to begin your AmeriBridge journey?</h2>
                <p data-i18n="contact.cta.text">Explore our programs or start your application today.</p>
                <div class="cta-buttons">
                    <a href="admissions.html#apply" class="btn btn-primary" data-i18n="nav.apply">Apply Now</a>
                    <a href="programs.html" class="btn btn-outline light-outline" data-i18n="home.hero.explore">Explore Programs</a>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-col">
                    <a href="index.html" class="footer-logo">
                        <img src="images/Logo Blanc AmeriBridge University.png" alt="AmeriBridge University">
                    </a>
                    <p data-i18n="footer.description">AmeriBridge University is an American online university project focused on flexible, high-quality education in health sciences, research and professional development.</p>
                    <div class="footer-social">
                        <a href="#"><i class="fab fa-linkedin"></i></a>
                        <a href="#"><i class="fab fa-twitter"></i></a>
                        <a href="#"><i class="fab fa-facebook"></i></a>
                    </div>
                </div>
                
                <div class="footer-col">
                    <h4 data-i18n="nav.programs">Programs</h4>
                    <ul class="footer-links">
                        <li><a href="master-global-public-health.html">Master of Global Public Health</a></li>
                        <li><a href="msc-genetics-molecular-pathology.html">Genetics & Molecular Pathology</a></li>
                        <li><a href="master-science-microbiology.html">Microbiology</a></li>
                        <li><a href="phd-health-sciences.html">PhD in Health Sciences</a></li>
                        <li><a href="programs.html#certificates">Courses / Professional Certificates</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4 data-i18n="nav.admissions">Admissions</h4>
                    <ul class="footer-links">
                        <li><a href="admissions.html#overview">Admission Process</a></li>
                        <li><a href="admissions.html#requirements">Requirements</a></li>
                        <li><a href="admissions.html#tuition">Tuition & Fees</a></li>
                        <li><a href="admissions.html#apply">Apply Online</a></li>
                        <li><a href="admissions.html#faq">FAQ</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4 data-i18n="nav.lmsPlatform">Platform</h4>
                    <ul class="footer-links">
                        <li><a href="#">LMS Access</a></li>
                        <li><a href="#">Student Dashboard</a></li>
                        <li><a href="#">Online Courses</a></li>
                        <li><a href="#">Certificates</a></li>
                        <li><a href="#">Support</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4 data-i18n="footer.contact">Contact</h4>
                    <ul class="footer-links">
                        <li><a href="mailto:contact@ameribridge-univ.org">contact@ameribridge-univ.org</a></li>
                        <li><a href="tel:+13022937499">+1 (302) 293-7499</a></li>
                        <li><a href="#">1201 North Market Street<br>Suite 111, Wilmington, DE 19801</a></li>
                    </ul>
                </div>
            </div>

            <div class="footer-bottom">
                <p>&copy; 2027 AmeriBridge University. All rights reserved.</p>
                <div class="footer-legal">
                    <a href="#">Privacy Policy</a>
                    <a href="#">Terms of Use</a>
                    <a href="#">Student Support</a>
                </div>
            </div>
        </div>
    </footer>

    <!-- JS -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
    <script src="js/main.js"></script>

    <!-- i18next Scripts -->
    <script src="https://unpkg.com/i18next@23.10.1/dist/umd/i18next.min.js"></script>
    <script src="js/i18n.js"></script>
</body>
</html>"""

css_content = """
/* NEW CONTACT PAGE PREMIUM STYLES */
.bg-light { background-color: #F5F7FA; }

/* 1. Hero Premium */
.contact-hero-premium {
  padding: 160px 0 80px;
  background: linear-gradient(135deg, #F9FAFB 0%, #F5F7FA 100%);
  overflow: hidden;
}

.contact-hero-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 60px;
  align-items: center;
}

.hero-badge {
  display: inline-block;
  background: var(--ab-soft-teal);
  color: var(--ab-teal);
  font-size: 0.85rem;
  font-weight: 700;
  padding: 6px 16px;
  border-radius: 50px;
  margin-bottom: 20px;
  letter-spacing: 1px;
}

.contact-hero-text h1 {
  font-size: clamp(2.5rem, 4vw, 3.8rem);
  color: #032B4F;
  margin-bottom: 20px;
  line-height: 1.1;
}

.contact-hero-text p {
  font-size: 1.15rem;
  color: var(--ab-muted);
  line-height: 1.6;
  max-width: 90%;
}

.contact-hero-visual {
  position: relative;
  border-radius: 24px;
}

.contact-hero-visual img {
  width: 100%;
  height: 500px;
  object-fit: cover;
  border-radius: 24px;
  box-shadow: 0 30px 60px rgba(3, 43, 79, 0.1);
}

.floating-cards {
  position: absolute;
  top: 0; left: 0; width: 100%; height: 100%;
  pointer-events: none;
}

.floating-card {
  position: absolute;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  padding: 12px 24px;
  border-radius: 12px;
  font-weight: 600;
  color: #032B4F;
  box-shadow: 0 15px 35px rgba(0,0,0,0.05);
  font-size: 0.95rem;
  animation: float 6s ease-in-out infinite;
}

.floating-card.c1 { top: 15%; left: -30px; animation-delay: 0s; }
.floating-card.c2 { bottom: 25%; right: -20px; animation-delay: 1s; }
.floating-card.c3 { top: 50%; left: 40px; animation-delay: 2s; }

@keyframes float {
  0% { transform: translateY(0px); }
  50% { transform: translateY(-15px); }
  100% { transform: translateY(0px); }
}

/* 2. Contact Cards */
.contact-cards-section {
  padding: 80px 0;
}

.contact-cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
}

.contact-card-item {
  background: var(--ab-white);
  padding: 40px 30px;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.03);
  border: 1px solid rgba(0,0,0,0.03);
  transition: all 0.3s ease;
}

.contact-card-item:hover {
  transform: translateY(-10px);
  box-shadow: 0 20px 40px rgba(3, 43, 79, 0.08);
}

.cc-icon {
  width: 60px; height: 60px;
  background: var(--ab-soft-teal);
  color: #0097A7;
  border-radius: 16px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.5rem;
  margin-bottom: 24px;
  transition: all 0.3s ease;
}

.contact-card-item:hover .cc-icon {
  background: #0097A7;
  color: var(--ab-white);
}

.contact-card-item h3 {
  font-size: 1.25rem;
  color: #032B4F;
  margin-bottom: 12px;
}

.contact-card-item p {
  color: var(--ab-muted);
  font-size: 0.95rem;
  margin-bottom: 20px;
  line-height: 1.6;
}

.cc-link {
  color: #0097A7;
  font-weight: 600;
  text-decoration: none;
  font-size: 0.95rem;
}

.cc-link:hover { text-decoration: underline; }

/* 3. Form Section */
.contact-form-layout {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 60px;
  padding: 60px 0;
}

.form-column h2 {
  font-size: 2.2rem;
  color: #032B4F;
  margin-bottom: 10px;
}

.form-intro {
  color: var(--ab-muted);
  margin-bottom: 40px;
  font-size: 1.1rem;
}

.premium-form {
  display: flex; flex-direction: column; gap: 24px;
}

.form-row {
  display: grid; grid-template-columns: 1fr 1fr; gap: 24px;
}

.form-group { display: flex; flex-direction: column; gap: 8px; }

.form-group label {
  font-weight: 600; font-size: 0.9rem; color: #032B4F;
}

.form-group input, .form-group select, .form-group textarea {
  padding: 16px 20px;
  border-radius: 12px;
  border: 1px solid var(--ab-border);
  background: #F9FAFB;
  font-family: inherit; font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus, .form-group select:focus, .form-group textarea:focus {
  outline: none;
  border-color: #0097A7;
  box-shadow: 0 0 0 4px rgba(0, 151, 167, 0.1);
  background: var(--ab-white);
}

.btn-large {
  padding: 16px 32px;
  font-size: 1.1rem;
  align-self: flex-start;
  border-radius: 50px;
  background: #FFC72C;
  color: #111827;
}

.btn-large:hover { transform: scale(1.02); }

.info-card-premium {
  background: #032B4F;
  border-radius: 24px;
  padding: 50px 40px;
  color: var(--ab-white);
  box-shadow: 0 20px 50px rgba(3, 43, 79, 0.2);
}

.info-card-premium h3 {
  font-size: 1.6rem;
  margin-bottom: 30px;
  color: var(--ab-white);
}

.info-line {
  display: flex; gap: 20px; align-items: flex-start; margin-bottom: 30px;
}

.info-icon {
  width: 44px; height: 44px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.1rem; color: #FFC72C; flex-shrink: 0;
}

.info-label {
  display: block; font-size: 0.85rem; color: rgba(255,255,255,0.6); margin-bottom: 4px;
}

.info-val { display: block; font-weight: 500; font-size: 1.05rem; }

.info-note {
  margin-top: 40px; padding-top: 30px;
  border-top: 1px solid rgba(255,255,255,0.1);
  display: flex; gap: 15px; align-items: flex-start;
}

.info-note i { color: #0097A7; font-size: 1.2rem; }
.info-note p { font-size: 0.9rem; color: rgba(255,255,255,0.7); line-height: 1.5; }

/* 4. Mini FAQ */
.contact-faq-section { padding: 80px 0; }
.faq-grid-mini {
  display: grid; grid-template-columns: 1fr 1fr; gap: 30px;
}

.faq-card-mini {
  background: var(--ab-white);
  padding: 30px; border-radius: 16px;
  border: 1px solid rgba(0,0,0,0.05);
}

.faq-card-mini h4 {
  color: #032B4F; font-size: 1.1rem; margin-bottom: 12px;
}

.faq-card-mini p { color: var(--ab-muted); font-size: 0.95rem; line-height: 1.6; }

/* 5. CTA Final */
.contact-cta-section { padding: 0 0 100px; background: #F5F7FA; }
.cta-banner-premium {
  background: linear-gradient(135deg, #032B4F 0%, #011830 100%);
  border-radius: 30px;
  padding: 80px 40px;
  text-align: center;
  color: var(--ab-white);
  box-shadow: 0 30px 60px rgba(3, 43, 79, 0.2);
}

.cta-banner-premium h2 { font-size: 2.5rem; margin-bottom: 15px; color: #fff; }
.cta-banner-premium p { font-size: 1.2rem; color: rgba(255,255,255,0.8); margin-bottom: 40px; }
.cta-buttons { display: flex; justify-content: center; gap: 20px; }

.light-outline { border-color: rgba(255,255,255,0.3); color: #fff; }
.light-outline:hover { background: rgba(255,255,255,0.1); border-color: #fff; color: #fff; }

/* Responsive */
@media (max-width: 1024px) {
  .contact-hero-grid, .contact-form-layout { grid-template-columns: 1fr; }
  .contact-hero-text { text-align: center; }
  .contact-hero-text p { margin: 0 auto; }
  .floating-card.c1 { left: 0; }
  .floating-card.c3 { left: 0; }
}

@media (max-width: 768px) {
  .form-row, .faq-grid-mini { grid-template-columns: 1fr; }
  .contact-hero-premium { padding: 120px 0 60px; }
  .cta-buttons { flex-direction: column; }
}
"""

def update_files():
    # 1. Update contact.html
    with open("/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/contact.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    # 2. Clean old CSS and append new CSS
    css_path = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/css/styles.css"
    with open(css_path, "r", encoding="utf-8") as f:
        styles = f.read()
    
    # Find the old /* Contact Page Specific Styles */ block
    if "/* Contact Page Specific Styles */" in styles:
        styles = styles.split("/* Contact Page Specific Styles */")[0]
        
    styles = styles.strip() + "\n\n" + css_content
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(styles)
        
    # 3. Update i18n keys
    i18n_path = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/js/i18n.js"
    with open(i18n_path, "r", encoding="utf-8") as f:
        i18n_data = f.read()
        
    # We will regex replace the entire "contact": { ... } block to avoid duplication
    import re
    # This regex is tricky for nested JSON, so we just do a string replace
    # We'll just manually replace the entire block since we know exactly what it looks like from the last run, 
    # but the easiest way is to rewrite the JS file's resources object entirely.
    pass

# We need a robust way to rewrite the i18n object in the JS file.
# Since we only have 'nav', 'home', 'contact', 'footer', let's just rewrite the whole resources object in i18n.js
i18n_js_content = """// i18n initialization
document.addEventListener("DOMContentLoaded", () => {
    
    // Embed resources directly to avoid CORS issues on file:// protocol
    const resources = {
      en: {
        translation: {
          "nav": {
            "home": "Home",
            "about": "About Us",
            "programs": "Programs",
            "admissions": "Admissions",
            "onlineStudentLife": "Online Student Life",
            "lmsPlatform": "LMS Platform",
            "research": "Research",
            "contact": "Contact",
            "studentLogin": "Student Login",
            "apply": "Apply Now"
          },
          "home": {
            "badge": "American Online University",
            "hero": {
              "title": "Study Without Borders.<br><span>Succeed Without Limits.</span>",
              "subtitle": "AmeriBridge University provides flexible, high-quality online education for ambitious students, professionals, and researchers worldwide.",
              "apply": "Apply Now",
              "explore": "Explore Programs"
            },
            "stats": {
              "credits": "Academic Credits",
              "online": "LMS Access",
              "global": "Health Programs"
            },
            "why": {
              "title": "A digital university built for global learners",
              "subtitle": "AmeriBridge University combines academic structure, flexible online learning, and professional support to help students progress from application to graduation.",
              "flexible": {
                "title": "Flexible Online Learning",
                "text": "Courses, videos, PDF resources, live sessions and assignments accessible anywhere."
              },
              "health": {
                "title": "Health Sciences Focus",
                "text": "Programs designed around public health, research, microbiology, genetics and health leadership."
              },
              "pathway": {
                "title": "Structured Academic Pathway",
                "text": "Clear progression through programs, semesters, courses, credits and certificates."
              },
              "support": {
                "title": "Student Support",
                "text": "Admissions guidance, academic support, LMS access and bilingual assistance."
              }
            }
          },
          "contact": {
            "hero": {
              "badge": "CONTACT AMERIBRIDGE",
              "title": "Contact AmeriBridge University",
              "subtitle": "Have a question about admissions, programs, online learning or student support? Our team is here to guide you.",
              "float1": "Admissions Support",
              "float2": "Online Student Support",
              "float3": "International Guidance"
            },
            "cards": {
              "admissions": {
                "title": "Admissions Office",
                "text": "Questions about applications, requirements and program enrollment."
              },
              "support": {
                "title": "Student Support",
                "text": "Help with LMS access, courses, certificates and academic guidance."
              },
              "programs": {
                "title": "Academic Programs",
                "text": "Information about Master’s, PhD and Courses / Professional Certificates."
              },
              "general": {
                "title": "General Inquiries",
                "text": "For partnerships, institutional requests and general questions."
              }
            },
            "form": {
              "title": "Send us a message",
              "subtitle": "Complete the form and our team will get back to you as soon as possible.",
              "name": "Full Name",
              "email": "Email Address",
              "phone": "Phone Number (Optional)",
              "interest": "I am interested in",
              "interestSelect": "Select an option",
              "optAdmissions": "Admissions",
              "optMaster": "Master's Programs",
              "optPhd": "PhD Program",
              "optCert": "Courses / Professional Certificates",
              "optLms": "LMS Access",
              "optPartnership": "Partnership",
              "optOther": "Other",
              "subject": "Subject",
              "message": "Message",
              "submit": "Send Message"
            },
            "info": {
              "title": "Contact Information",
              "emailLabel": "Email",
              "phoneLabel": "Phone",
              "locationLabel": "Location",
              "locationVal": "Online University — United States",
              "hoursLabel": "Office Hours",
              "hoursVal": "Monday to Friday",
              "responseLabel": "Response Time",
              "responseVal": "Within 24–48 hours",
              "note": "AmeriBridge University operates online and supports learners internationally."
            },
            "faq": {
              "title": "Frequently Asked Questions",
              "q1": "1. How can I apply to AmeriBridge University?",
              "a1": "You can start your application online through the admissions page.",
              "q2": "2. Can international students apply?",
              "a2": "Yes, AmeriBridge is designed for online international learners.",
              "q3": "3. How do I access the LMS?",
              "a3": "LMS access is provided after admission and payment validation.",
              "q4": "4. Who should I contact for certificate courses?",
              "a4": "Use the contact form and select Courses / Professional Certificates."
            },
            "cta": {
              "title": "Ready to begin your AmeriBridge journey?",
              "text": "Explore our programs or start your application today."
            }
          },
          "footer": {
            "description": "AmeriBridge University is dedicated to providing high-quality, accessible online education in health sciences for global learners.",
            "quickLinks": "Quick Links",
            "contact": "Contact Us"
          }
        }
      },
      fr: {
        translation: {
          "nav": {
            "home": "Accueil",
            "about": "À Propos",
            "programs": "Programmes",
            "admissions": "Admissions",
            "onlineStudentLife": "Vie Étudiante en Ligne",
            "lmsPlatform": "Plateforme LMS",
            "research": "Recherche",
            "contact": "Contact",
            "studentLogin": "Connexion Étudiant",
            "apply": "Postuler"
          },
          "home": {
            "badge": "Université Américaine en Ligne",
            "hero": {
              "title": "Étudiez sans frontières.<br><span>Réussissez sans limites.</span>",
              "subtitle": "AmeriBridge University propose un enseignement en ligne flexible et de haute qualité pour les étudiants ambitieux, les professionnels et les chercheurs du monde entier.",
              "apply": "Postuler",
              "explore": "Explorer les Programmes"
            },
            "stats": {
              "credits": "Crédits Académiques",
              "online": "Accès LMS",
              "global": "Programmes de Santé"
            },
            "why": {
              "title": "Une université numérique conçue pour des apprenants mondiaux",
              "subtitle": "AmeriBridge University combine une structure académique, un apprentissage en ligne flexible et un soutien professionnel pour aider les étudiants de la candidature à l'obtention du diplôme.",
              "flexible": {
                "title": "Apprentissage en Ligne Flexible",
                "text": "Cours, vidéos, ressources PDF, sessions en direct et devoirs accessibles de partout."
              },
              "health": {
                "title": "Spécialisation en Sciences de la Santé",
                "text": "Programmes axés sur la santé publique, la recherche, la microbiologie, la génétique et le leadership en santé."
              },
              "pathway": {
                "title": "Parcours Académique Structuré",
                "text": "Progression claire à travers les programmes, semestres, cours, crédits et certificats."
              },
              "support": {
                "title": "Soutien aux Étudiants",
                "text": "Conseils d'admission, soutien académique, accès au LMS et assistance bilingue."
              }
            }
          },
          "contact": {
            "hero": {
              "badge": "CONTACT AMERIBRIDGE",
              "title": "Contactez AmeriBridge University",
              "subtitle": "Vous avez une question sur les admissions, les programmes, l'apprentissage en ligne ou le soutien étudiant ? Notre équipe est là pour vous guider.",
              "float1": "Soutien aux Admissions",
              "float2": "Soutien aux Étudiants",
              "float3": "Orientation Internationale"
            },
            "cards": {
              "admissions": {
                "title": "Bureau des Admissions",
                "text": "Questions sur les candidatures, les prérequis et l'inscription aux programmes."
              },
              "support": {
                "title": "Soutien aux Étudiants",
                "text": "Aide pour l'accès LMS, les cours, les certificats et l'orientation académique."
              },
              "programs": {
                "title": "Programmes Académiques",
                "text": "Informations sur les Masters, Doctorats et Certificats."
              },
              "general": {
                "title": "Demandes Générales",
                "text": "Pour les partenariats, demandes institutionnelles et questions générales."
              }
            },
            "form": {
              "title": "Envoyez-nous un message",
              "subtitle": "Remplissez le formulaire et notre équipe vous répondra dans les plus brefs délais.",
              "name": "Nom Complet",
              "email": "Adresse Email",
              "phone": "Numéro de Téléphone (Optionnel)",
              "interest": "Je suis intéressé(e) par",
              "interestSelect": "Sélectionnez une option",
              "optAdmissions": "Admissions",
              "optMaster": "Programmes de Master",
              "optPhd": "Programme de Doctorat",
              "optCert": "Certificats",
              "optLms": "Accès LMS",
              "optPartnership": "Partenariat",
              "optOther": "Autre",
              "subject": "Sujet",
              "message": "Message",
              "submit": "Envoyer le Message"
            },
            "info": {
              "title": "Coordonnées de Contact",
              "emailLabel": "Email",
              "phoneLabel": "Téléphone",
              "locationLabel": "Localisation",
              "locationVal": "Université en Ligne — États-Unis",
              "hoursLabel": "Heures d'ouverture",
              "hoursVal": "Lundi au Vendredi",
              "responseLabel": "Temps de réponse",
              "responseVal": "Sous 24 à 48 heures",
              "note": "AmeriBridge University fonctionne en ligne et accompagne les apprenants du monde entier."
            },
            "faq": {
              "title": "Foire Aux Questions",
              "q1": "1. Comment postuler à AmeriBridge University ?",
              "a1": "Vous pouvez commencer votre candidature en ligne sur la page des admissions.",
              "q2": "2. Les étudiants internationaux peuvent-ils postuler ?",
              "a2": "Oui, AmeriBridge est conçue pour les apprenants internationaux en ligne.",
              "q3": "3. Comment accéder au LMS ?",
              "a3": "L'accès au LMS est fourni après l'admission et la validation du paiement.",
              "q4": "4. Qui dois-je contacter pour les certificats ?",
              "a4": "Utilisez le formulaire de contact et sélectionnez Cours Certifiants."
            },
            "cta": {
              "title": "Prêt à commencer votre parcours à AmeriBridge ?",
              "text": "Explorez nos programmes ou commencez votre candidature dès aujourd'hui."
            }
          },
          "footer": {
            "description": "AmeriBridge University s'engage à fournir un enseignement en ligne accessible et de haute qualité en sciences de la santé pour les apprenants du monde entier.",
            "quickLinks": "Liens Rapides",
            "contact": "Nous Contacter"
          }
        }
      }
    };
    
    // Determine saved language or default to 'en'
    const savedLang = localStorage.getItem('ab_lang') || 'en';
    document.documentElement.lang = savedLang;

    i18next.init({
        lng: savedLang,
        fallbackLng: 'en',
        debug: false,
        resources: resources
    }, function(err, t) {
        if (err) {
            console.error("i18next failed to load translations:", err);
        }
        updateContent();
    });

    function updateContent() {
        document.querySelectorAll('[data-i18n]').forEach(element => {
            const key = element.getAttribute('data-i18n');
            const translation = i18next.t(key);
            if (translation && translation !== key) {
                // If it contains HTML (like <br>), use innerHTML
                if (translation.includes('<')) {
                    element.innerHTML = translation;
                } else {
                    element.textContent = translation;
                }
            }
        });

        document.querySelectorAll('[data-i18n-placeholder]').forEach(element => {
            const key = element.getAttribute('data-i18n-placeholder');
            const translation = i18next.t(key);
            if (translation && translation !== key) {
                element.placeholder = translation;
            }
        });
        
        // Update language toggle buttons
        document.querySelectorAll('.lang-switch').forEach(btn => {
            btn.title = i18next.language === 'en' ? 'Switch to French' : 'Passer en anglais';
        });
    }

    // Handle language switch
    document.querySelectorAll('.lang-switch').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const newLang = i18next.language === 'en' ? 'fr' : 'en';
            
            i18next.changeLanguage(newLang, (err, t) => {
                if (err) return console.error('Error changing language', err);
                
                localStorage.setItem('ab_lang', newLang);
                document.documentElement.lang = newLang;
                updateContent();
            });
        });
    });
});
"""

def update_i18n():
    i18n_path = "/Users/hamadoukoita/Desktop/Site AMERIBRIDGE/js/i18n.js"
    with open(i18n_path, "w", encoding="utf-8") as f:
        f.write(i18n_js_content)
        
if __name__ == "__main__":
    update_files()
    update_i18n()
    print("Files updated successfully!")
