import re

with open('about.html', 'r', encoding='utf-8') as f:
    about_content = f.read()

# Extract Navbar
header_part = about_content[:about_content.find('</nav>') + 6]
# Fix active link
header_part = header_part.replace('href="about.html" class="nav-link active"', 'href="about.html" class="nav-link"')
header_part = header_part.replace('href="programs.html" class="nav-link"', 'href="programs.html" class="nav-link active"')

header_part = re.sub(r'<title>.*?</title>', '<title>Advanced English 3 | AmeriBridge University</title>', header_part)
header_part = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Explore the AmeriBridge Advanced English 3 program and register your interest for the online session planned for September 2026.">', header_part)

# Extract Footer
footer_part = about_content[about_content.find('<footer>'):]

main_content = """
    <!-- Section 1 — Hero -->
    <header class="cert-hero" style="background: linear-gradient(135deg, var(--ab-navy-2) 0%, var(--ab-navy) 100%);">
        <div class="container">
            <div class="hero-flex">
                <div class="hero-content-left" style="color: white;">
                    <div class="hero-badge" style="display: inline-flex; padding: 6px 12px; background: rgba(255,199,44,0.15); color: var(--ab-gold); border-radius: 20px; font-weight: 700; font-size: 0.8rem; margin-bottom: 20px; border: 1px solid rgba(255,199,44,0.3);" data-i18n="adv_eng_3.hero_badge">ENROLLMENT INTEREST OPEN — SEPTEMBER 2026</div>
                    <h1 style="color: var(--ab-white); font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 20px;" data-i18n="adv_eng_3.hero_title">Advanced English 3</h1>
                    <p class="lead" style="color: rgba(255,255,255,0.9); font-size: 1.25rem; font-weight: 500; margin-bottom: 15px;" data-i18n="adv_eng_3.hero_subtitle">Master advanced English communication for demanding academic, professional and international environments.</p>
                    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem; margin-bottom: 30px;" data-i18n="adv_eng_3.hero_intro">Advanced English 3 is designed for experienced learners who want to communicate with greater sophistication, precision and confidence in complex real-world situations.</p>
                    
                    <div class="cta-btns" style="display: flex; gap: 15px; flex-wrap: wrap;">
                        <a href="english-program-september-2026.html#interest-form" class="btn btn-primary" data-i18n="adv_eng_3.btn_register">Register Your Interest</a>
                        <a href="#overview" class="btn btn-outline-white" data-i18n="adv_eng_3.btn_details">View Program Details</a>
                    </div>
                </div>

                <div class="hero-visual-right">
                    <div class="phd-visual-card" style="box-shadow: 0 30px 60px rgba(0, 31, 63, 0.3); border-radius: var(--ab-radius); overflow: hidden;">
                        <img src="images/smiling-young-black-female-student-sitting-with-laptop-showing-ok-gesture.jpg" alt="Advanced English 3 Learner" class="program-hero-img" style="width: 100%; height: 100%; object-fit: cover;">
                    </div>
                </div>
            </div>
        </div>
    </header>

    <!-- Section 2 — Informations Principales -->
    <section class="snapshot-section" style="padding: 60px 0; background: var(--ab-bg);">
        <div class="container">
            <div class="cert-snapshot-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px;">
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-layer-group" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="adv_eng_3.info_level_label">Program Level</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="adv_eng_3.info_level">Advanced English</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-book-open" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="adv_eng_3.info_course_label">Course</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="adv_eng_3.info_course">Advanced English 3</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-calendar-alt" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="adv_eng_3.info_session_label">Session</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="adv_eng_3.info_session">September 2026</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-laptop" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="adv_eng_3.info_format_label">Learning Format</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="adv_eng_3.info_format">Online</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-file-signature" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="adv_eng_3.info_type_label">Application Type</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="adv_eng_3.info_type">Expression of Interest</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 3 — Program Overview -->
    <section id="overview" class="section" style="padding: 80px 0; background: white;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto; text-align: center;">
                <h2 style="color: var(--ab-navy); font-size: 2.5rem; margin-bottom: 30px;" data-i18n="adv_eng_3.overview_title">Program Overview</h2>
                <p style="font-size: 1.15rem; color: var(--ab-text); line-height: 1.8; margin-bottom: 20px;" data-i18n="adv_eng_3.overview_p1">Advanced English 3 focuses on sophisticated language use, advanced fluency and precise communication. Learners strengthen their ability to understand complex spoken and written English, express nuanced ideas and communicate effectively in high-level academic and professional contexts.</p>
                <p style="font-size: 1.15rem; color: var(--ab-text); line-height: 1.8;" data-i18n="adv_eng_3.overview_p2">The course emphasizes critical thinking, structured argumentation, advanced vocabulary, complex grammar, academic writing and professional communication.</p>
            </div>
        </div>
    </section>

    <!-- Section 4 — Who This Program Is For & 5 — Learning Objectives -->
    <section class="section" style="padding: 80px 0; background: var(--ab-bg);">
        <div class="container">
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px;">
                <!-- Who -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="adv_eng_3.who_title">Who Is This Program For?</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_1">Communicate confidently in advanced professional settings</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_2">Participate in complex discussions and debates</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_3">Strengthen academic and analytical writing</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_4">Understand advanced spoken and written English</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_5">Improve formal presentations</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_6">Develop precise and nuanced vocabulary</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_7">Prepare for international study or professional environments</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.who_8">Refine pronunciation, fluency and communication style</span></li>
                    </ul>
                </div>
                <!-- Objectives -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="adv_eng_3.obj_title">What You Will Develop</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_1">Advanced fluency and spontaneous communication</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_2">Precise and nuanced vocabulary</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_3">Complex grammatical structures</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_4">Critical reading and interpretation</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_5">Academic and analytical writing</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_6">Formal presentations and public speaking</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_7">Argumentation and debate skills</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_8">Professional and intercultural communication</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_9">Advanced listening and note-taking</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="adv_eng_3.obj_10">Clear and persuasive expression</span></li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 6 — Course Content -->
    <section class="section" style="padding: 80px 0; background: white;">
        <div class="container">
            <div class="section-title text-center" style="margin-bottom: 50px;">
                <h2 style="color: var(--ab-navy); font-size: 2.5rem;" data-i18n="adv_eng_3.content_title">Course Content</h2>
            </div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px;">
                <!-- content modules -->
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_1">1. Advanced Fluency and Natural Communication</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_2">2. Precision in Vocabulary and Expression</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_3">3. Complex Grammar in Context</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_4">4. Critical Listening and Interpretation</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_5">5. Advanced Reading and Text Analysis</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_6">6. Academic and Analytical Writing</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_7">7. Argumentation, Debate and Persuasion</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_8">8. Professional Presentations and Public Speaking</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_9">9. Intercultural Communication</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="adv_eng_3.content_10">10. Integrated Advanced Language Practice</div>
            </div>
            <div style="text-align: center; margin-top: 30px;">
                <p style="font-size: 0.95rem; color: var(--ab-muted); font-style: italic;" data-i18n="adv_eng_3.content_note">Course topics may be adjusted according to the final academic plan and learner needs.</p>
            </div>
        </div>
    </section>

    <!-- Section 9 — Difference Between AE2 and AE3 -->
    <section class="section" style="padding: 60px 0; background: var(--ab-bg);">
        <div class="container">
            <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 20px; text-align: center;" data-i18n="adv_eng_3.diff_title">How Advanced English 3 Builds on Advanced English 2</h3>
                <p style="font-size: 1.1rem; color: var(--ab-text); line-height: 1.8; text-align: center; max-width: 800px; margin: 0 auto;" data-i18n="adv_eng_3.diff_text">Advanced English 2 focuses on strengthening fluency, accuracy and confidence. Advanced English 3 builds on those skills by introducing more complex communication, critical analysis, advanced writing, structured argumentation and high-level professional and academic language.</p>
            </div>
        </div>
    </section>

    <!-- Section 7 — Learning Experience & 8 — Entry Level & 10 — Outcomes -->
    <section class="section" style="padding: 80px 0; background: var(--ab-bg);">
        <div class="container">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px;">
                
                <!-- Experience -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <div style="margin-bottom: 20px;"><i class="fas fa-laptop-house" style="font-size: 2.5rem; color: var(--ab-teal);"></i></div>
                    <h3 style="color: var(--ab-navy); font-size: 1.5rem; margin-bottom: 20px;" data-i18n="adv_eng_3.exp_title">Learning Experience</h3>
                    <ul style="list-style: none; padding: 0; color: var(--ab-text);">
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_1">Online learning</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_2">Interactive live or guided activities</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_3">Speaking and discussion practice</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_4">Advanced reading exercises</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_5">Analytical writing assignments</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_6">Presentations</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_7">Instructor feedback</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_8">Individual and collaborative activities</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.exp_9">Practical communication scenarios</span></li>
                    </ul>
                </div>

                <!-- Entry Level -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <div style="margin-bottom: 20px;"><i class="fas fa-user-check" style="font-size: 2.5rem; color: var(--ab-teal);"></i></div>
                    <h3 style="color: var(--ab-navy); font-size: 1.5rem; margin-bottom: 20px;" data-i18n="adv_eng_3.entry_title">Recommended Entry Level</h3>
                    <p style="color: var(--ab-text); line-height: 1.7;" data-i18n="adv_eng_3.entry_text">This course is intended for learners who already demonstrate a strong upper-intermediate or advanced foundation in English. A placement assessment may be used to confirm that Advanced English 3 is the appropriate level before enrollment.</p>
                </div>

                <!-- Outcomes -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <div style="margin-bottom: 20px;"><i class="fas fa-route" style="font-size: 2.5rem; color: var(--ab-teal);"></i></div>
                    <h3 style="color: var(--ab-navy); font-size: 1.5rem; margin-bottom: 20px; line-height: 1.4;" data-i18n="adv_eng_3.outcomes_title">By the End of the Course, Learners Should Be Better Prepared To:</h3>
                    <ul style="list-style: none; padding: 0; color: var(--ab-text);">
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_1">Communicate confidently in complex situations</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_2">Express nuanced and well-structured ideas</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_3">Participate in advanced discussions and debates</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_4">Understand demanding spoken and written materials</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_5">Produce clearer academic and professional writing</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_6">Deliver more effective presentations</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_7">Adapt English communication to different audiences</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="adv_eng_3.outcomes_8">Operate more effectively in international environments</span></li>
                    </ul>
                </div>

            </div>
        </div>
    </section>

    <!-- Section 11 — Certificate Information -->
    <section class="section" style="padding: 60px 0; background: white;">
        <div class="container">
            <div style="background: rgba(0, 151, 178, 0.05); border-left: 5px solid var(--ab-teal); padding: 30px; border-radius: 0 12px 12px 0; max-width: 800px; margin: 0 auto; display: flex; gap: 20px; align-items: flex-start;">
                <i class="fas fa-certificate" style="font-size: 2rem; color: var(--ab-teal);"></i>
                <div>
                    <h3 style="color: var(--ab-navy); margin-bottom: 10px; font-size: 1.3rem;" data-i18n="adv_eng_3.cert_title">Certificate Information</h3>
                    <p style="color: var(--ab-text); line-height: 1.6; margin: 0;" data-i18n="adv_eng_3.cert_text">Information regarding course completion recognition or certification will be communicated by the AmeriBridge team before enrollment.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 12 — Session September 2026 -->
    <section class="section" style="padding: 80px 0; background: linear-gradient(135deg, var(--ab-navy) 0%, var(--ab-navy-2) 100%); color: white; text-align: center;">
        <div class="container">
            <div style="max-width: 700px; margin: 0 auto;">
                <h2 style="font-size: 2.5rem; margin-bottom: 25px; color: var(--ab-white);" data-i18n="adv_eng_3.session_title">September 2026 Session</h2>
                <p style="font-size: 1.2rem; margin-bottom: 30px; color: rgba(255,255,255,0.9);" data-i18n="adv_eng_3.session_text">AmeriBridge is currently collecting expressions of interest for the Advanced English 3 session planned for September 2026.</p>
                
                <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 15px; margin-bottom: 40px;">
                    <span style="background: rgba(255,255,255,0.1); padding: 8px 16px; border-radius: 20px; font-size: 0.95rem; border: 1px solid rgba(255,255,255,0.2);" data-i18n="adv_eng_3.session_badge_1"><i class="fas fa-laptop" style="margin-right: 8px; color: var(--ab-teal);"></i> Online learning</span>
                    <span style="background: rgba(255,255,255,0.1); padding: 8px 16px; border-radius: 20px; font-size: 0.95rem; border: 1px solid rgba(255,255,255,0.2);" data-i18n="adv_eng_3.session_badge_2"><i class="fas fa-comment-dots" style="margin-right: 8px; color: var(--ab-gold);"></i> Advanced English training</span>
                    <span style="background: rgba(255,255,255,0.1); padding: 8px 16px; border-radius: 20px; font-size: 0.95rem; border: 1px solid rgba(255,255,255,0.2);" data-i18n="adv_eng_3.session_badge_3"><i class="fas fa-door-open" style="margin-right: 8px; color: #10B981;"></i> Expression of interest currently open</span>
                    <span style="background: rgba(255,255,255,0.1); padding: 8px 16px; border-radius: 20px; font-size: 0.95rem; border: 1px solid rgba(255,255,255,0.2);" data-i18n="adv_eng_3.session_badge_4"><i class="fas fa-calendar-alt" style="margin-right: 8px; color: var(--ab-teal);"></i> Final schedule to be communicated</span>
                    <span style="background: rgba(255,255,255,0.1); padding: 8px 16px; border-radius: 20px; font-size: 0.95rem; border: 1px solid rgba(255,255,255,0.2);" data-i18n="adv_eng_3.session_badge_5"><i class="fas fa-clipboard-check" style="margin-right: 8px; color: var(--ab-teal);"></i> Placement assessment may be required</span>
                </div>

                <a href="english-program-september-2026.html#interest-form" class="btn btn-primary btn-lg" data-i18n="adv_eng_3.btn_register">Register Your Interest</a>
                
                <!-- Section 13 — Note Importante -->
                <p style="font-size: 0.9rem; color: rgba(255,255,255,0.6); margin-top: 25px; line-height: 1.5;" data-i18n="adv_eng_3.session_note">Submitting an expression-of-interest form does not constitute final admission. The AmeriBridge team will contact applicants with further information and next steps.</p>
            </div>
        </div>
    </section>

    <!-- Section 14 — FAQ -->
    <section class="section" style="padding: 80px 0; background: var(--ab-bg);">
        <div class="container">
            <div class="section-title text-center" style="margin-bottom: 50px;">
                <h2 style="color: var(--ab-navy); font-size: 2.5rem;" data-i18n="adv_eng_3.faq_title">Frequently Asked Questions</h2>
            </div>
            <div class="faq-accordion" style="max-width: 800px; margin: 0 auto;">
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="adv_eng_3.faq_q1">Is Advanced English 3 open for September 2026?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="adv_eng_3.faq_a1">AmeriBridge is currently collecting expressions of interest for the session planned for September 2026.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="adv_eng_3.faq_q2">Is the course online?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="adv_eng_3.faq_a2">The program is planned as an online learning experience. Final delivery details will be communicated before enrollment.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="adv_eng_3.faq_q3">Who is Advanced English 3 designed for?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="adv_eng_3.faq_a3">The course is intended for learners with a strong upper-intermediate or advanced foundation in English who want to develop more sophisticated academic, professional and international communication skills.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="adv_eng_3.faq_q4">Do I need to complete Advanced English 2 first?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="adv_eng_3.faq_a4">Completion of Advanced English 2 may be helpful, but placement will depend on the learner’s current English level and any assessment used by AmeriBridge.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="adv_eng_3.faq_q5">Does submitting the form guarantee admission?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="adv_eng_3.faq_a5">No. The form registers your interest. Final admission details will be communicated by the AmeriBridge team.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="adv_eng_3.faq_q6">Will a certificate be awarded?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="adv_eng_3.faq_a6">Information regarding course completion recognition or certification will be confirmed before enrollment.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

with open('advanced-english-3.html', 'w', encoding='utf-8') as f:
    f.write(header_part + main_content + footer_part)
