import re

with open('about.html', 'r', encoding='utf-8') as f:
    about_content = f.read()

# Extract Navbar
header_part = about_content[:about_content.find('</nav>') + 6]
# Fix active link
header_part = header_part.replace('href="about.html" class="nav-link active"', 'href="about.html" class="nav-link"')
header_part = header_part.replace('href="programs.html" class="nav-link"', 'href="programs.html" class="nav-link active"')

header_part = re.sub(r'<title>.*?</title>', '<title>Global Health Policy | AmeriBridge University</title>', header_part)
header_part = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Explore the AmeriBridge Global Health Policy course, an elective within the Master of Global Public Health focused on health governance, policy analysis and global health decision-making.">', header_part)

# Add Breadcrumb after navbar if needed. We'll just add it to the top of the main content instead.
# The user said: "Si les autres pages de cours utilisent déjà un breadcrumb, ajouter... Ne crée pas un breadcrumb si les autres pages n’en utilisent pas."
# advanced-english-2.html didn't have one, so we won't add one to keep it uniform.

# Extract Footer
footer_part = about_content[about_content.find('<footer>'):]

main_content = """
    <!-- Section 1 — Hero -->
    <header class="cert-hero" style="background: linear-gradient(135deg, var(--ab-navy-2) 0%, var(--ab-navy) 100%);">
        <div class="container">
            <div class="hero-flex">
                <div class="hero-content-left" style="color: white;">
                    <div class="hero-badge" style="display: inline-flex; padding: 6px 12px; background: rgba(255,199,44,0.15); color: var(--ab-gold); border-radius: 20px; font-weight: 700; font-size: 0.8rem; margin-bottom: 20px; border: 1px solid rgba(255,199,44,0.3);" data-i18n="gh_policy.hero_badge">MASTER OF GLOBAL PUBLIC HEALTH — ELECTIVE COURSE</div>
                    <h1 style="color: var(--ab-white); font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 20px;" data-i18n="gh_policy.hero_title">Global Health Policy</h1>
                    <p class="lead" style="color: rgba(255,255,255,0.9); font-size: 1.25rem; font-weight: 500; margin-bottom: 15px;" data-i18n="gh_policy.hero_subtitle">Explore how health policies are developed, implemented and evaluated across national and international health systems.</p>
                    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem; margin-bottom: 30px;" data-i18n="gh_policy.hero_intro">Global Health Policy examines the political, economic, social and institutional forces that shape health priorities and decision-making around the world.</p>
                    
                    <div class="cta-btns" style="display: flex; gap: 15px; flex-wrap: wrap;">
                        <a href="english-program-september-2026.html#interest-form" class="btn btn-primary" data-i18n="gh_policy.btn_apply">Apply Now</a>
                        <a href="master-global-public-health.html" class="btn btn-outline-white" data-i18n="gh_policy.btn_master">View Master’s Program</a>
                    </div>
                </div>

                <div class="hero-visual-right">
                    <div class="phd-visual-card" style="box-shadow: 0 30px 60px rgba(0, 31, 63, 0.3); border-radius: var(--ab-radius); overflow: hidden;">
                        <img src="images/about_community.png" alt="Global Health Policy context" class="program-hero-img" style="width: 100%; height: 100%; object-fit: cover;">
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
                    <i class="fas fa-graduation-cap" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="gh_policy.info_program_label">Program</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="gh_policy.info_program">Master of Global Public Health</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-layer-group" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="gh_policy.info_type_label">Course Type</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="gh_policy.info_type">Elective Course</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-medal" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="gh_policy.info_credits_label">Credits</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="gh_policy.info_credits">4 Credits</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-laptop" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="gh_policy.info_format_label">Learning Format</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="gh_policy.info_format">Online</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 3 — Course Overview -->
    <section class="section" style="padding: 80px 0; background: white;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto; text-align: center;">
                <h2 style="color: var(--ab-navy); font-size: 2.5rem; margin-bottom: 30px;" data-i18n="gh_policy.overview_title">Course Overview</h2>
                <p style="font-size: 1.15rem; color: var(--ab-text); line-height: 1.8; margin-bottom: 20px;" data-i18n="gh_policy.overview_p1">Global Health Policy introduces students to the processes through which health priorities are identified, transformed into public policy and implemented through health systems and institutions.</p>
                <p style="font-size: 1.15rem; color: var(--ab-text); line-height: 1.8;" data-i18n="gh_policy.overview_p2">The course explores the relationships between governments, international organizations, civil society, communities, donors and other stakeholders involved in global health decision-making.</p>
            </div>
        </div>
    </section>

    <!-- Section 4 — Why Global Health Policy Matters & 5 — Learning Objectives -->
    <section class="section" style="padding: 80px 0; background: var(--ab-bg);">
        <div class="container">
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px;">
                <!-- Why it matters -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="gh_policy.why_title">Why Global Health Policy Matters</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.why_1">Its influence on access to care</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.why_2">Its role in disease prevention</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.why_3">Its impact on health resources</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.why_4">Its contribution to reducing inequalities</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.why_5">Its importance in managing health crises</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.why_6">Its role in international cooperation</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.why_7">Its influence on population health</span></li>
                    </ul>
                </div>
                <!-- Objectives -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="gh_policy.obj_title">What You Will Develop</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_1">Understanding of health policy development</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_2">Analysis of global health governance</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_3">Critical evaluation of health policies</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_4">Stakeholder and institutional analysis</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_5">Understanding of health systems and financing</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_6">Policy research and evidence interpretation</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_7">Strategic thinking for public health decision-making</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullseye" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.obj_8">Communication of policy recommendations</span></li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 6 — Key Topics -->
    <section class="section" style="padding: 80px 0; background: white;">
        <div class="container">
            <div class="section-title text-center" style="margin-bottom: 50px;">
                <h2 style="color: var(--ab-navy); font-size: 2.5rem;" data-i18n="gh_policy.content_title">Key Topics</h2>
            </div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px;">
                <!-- content modules -->
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_1">1. Introduction to Health Policy</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_2">2. Global Health Governance</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_3">3. Health Systems and Public Institutions</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_4">4. Policy Development and Decision-Making</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_5">5. Health Financing and Resource Allocation</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_6">6. Equity, Access and Social Justice</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_7">7. International Organizations and Global Partnerships</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_8">8. Policy Responses to Global Health Emergencies</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_9">9. Evidence-Informed Health Policy</div>
                <div style="padding: 20px; background: var(--ab-bg); border-radius: 12px; border-left: 4px solid var(--ab-teal); font-weight: 600; color: var(--ab-text);" data-i18n="gh_policy.content_10">10. Policy Implementation and Evaluation</div>
            </div>
            <div style="text-align: center; margin-top: 30px;">
                <p style="font-size: 0.95rem; color: var(--ab-muted); font-style: italic;" data-i18n="gh_policy.content_note">Course topics may be adjusted according to the final academic plan and instructional requirements.</p>
            </div>
        </div>
    </section>

    <!-- Section 7 — Global Health Actors & 8 — Policy Analysis Framework -->
    <section class="section" style="padding: 80px 0; background: var(--ab-bg);">
        <div class="container">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 40px;">
                
                <!-- Actors -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <div style="margin-bottom: 20px;"><i class="fas fa-users" style="font-size: 2.5rem; color: var(--ab-teal);"></i></div>
                    <h3 style="color: var(--ab-navy); font-size: 1.5rem; margin-bottom: 20px;" data-i18n="gh_policy.actors_title">Global Health Actors</h3>
                    <ul style="list-style: none; padding: 0; color: var(--ab-text);">
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_1">National governments</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_2">Ministries of health</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_3">Local health authorities</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_4">International organizations</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_5">Non-governmental organizations</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_6">Research institutions</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_7">Funding organizations</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_8">Health professionals</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_9">Communities and civil society</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.actors_10">Private-sector actors</span></li>
                    </ul>
                </div>

                <!-- Framework -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <div style="margin-bottom: 20px;"><i class="fas fa-sitemap" style="font-size: 2.5rem; color: var(--ab-teal);"></i></div>
                    <h3 style="color: var(--ab-navy); font-size: 1.5rem; margin-bottom: 20px;" data-i18n="gh_policy.framework_title">Policy Analysis Framework</h3>
                    <p style="color: var(--ab-text); line-height: 1.7; margin-bottom: 15px;" data-i18n="gh_policy.framework_intro">Students will learn to examine policies across multiple dimensions:</p>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_1">Health problem addressed</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_2">Policy objectives</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_3">Stakeholders</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_4">Available evidence</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_5">Political and institutional context</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_6">Financing</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_7">Implementation mechanisms</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_8">Equity implications</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_9">Expected and unintended effects</span>
                        <span style="background: rgba(0, 151, 178, 0.05); padding: 10px; border-radius: 8px; font-size: 0.95rem; color: var(--ab-navy);" data-i18n="gh_policy.fw_10">Monitoring and evaluation</span>
                    </div>
                </div>

            </div>
        </div>
    </section>

    <!-- Section 9 — Learning Experience & 10 — Possible Assessment Activities -->
    <section class="section" style="padding: 80px 0; background: white;">
        <div class="container">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 40px;">
                
                <!-- Experience -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <div style="margin-bottom: 20px;"><i class="fas fa-laptop-house" style="font-size: 2.5rem; color: var(--ab-teal);"></i></div>
                    <h3 style="color: var(--ab-navy); font-size: 1.5rem; margin-bottom: 20px;" data-i18n="gh_policy.exp_title">Learning Experience</h3>
                    <ul style="list-style: none; padding: 0; color: var(--ab-text);">
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_1">Policy case studies</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_2">Analysis of real-world health challenges</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_3">Guided readings</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_4">Discussions and debates</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_5">Policy briefs</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_6">Written analysis</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_7">Individual or collaborative activities</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.exp_8">Instructor feedback</span></li>
                    </ul>
                </div>

                <!-- Assessment -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <div style="margin-bottom: 20px;"><i class="fas fa-tasks" style="font-size: 2.5rem; color: var(--ab-teal);"></i></div>
                    <h3 style="color: var(--ab-navy); font-size: 1.5rem; margin-bottom: 20px;" data-i18n="gh_policy.assessment_title">Possible Learning and Assessment Activities</h3>
                    <ul style="list-style: none; padding: 0; color: var(--ab-text); margin-bottom: 20px;">
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.assessment_1">Policy analysis assignments</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.assessment_2">Case-study reviews</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.assessment_3">Discussion participation</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.assessment_4">Presentation of policy recommendations</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.assessment_5">Policy brief writing</span></li>
                        <li style="margin-bottom: 10px; display: flex; gap: 10px;"><i class="fas fa-angle-right" style="color: var(--ab-gold); margin-top: 4px;"></i><span data-i18n="gh_policy.assessment_6">Comparative health-policy analysis</span></li>
                    </ul>
                    <p style="font-size: 0.9rem; color: var(--ab-muted); font-style: italic;" data-i18n="gh_policy.assessment_note">Final assessment modalities will be confirmed in the official syllabus.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 11 — Who This Course Is For & 13 — Career Relevance -->
    <section class="section" style="padding: 80px 0; background: var(--ab-bg);">
        <div class="container">
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px;">
                <!-- Who -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="gh_policy.who_course_title">Who Is This Course For?</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_1">Public health</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_2">Health administration</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_3">Health systems</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_4">International development</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_5">Governmental and non-governmental organizations</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_6">Policy analysis</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_7">Program management</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check-circle" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.who_c_8">Global health leadership</span></li>
                    </ul>
                </div>
                <!-- Career -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="gh_policy.career_title">Career Relevance</h3>
                    <p style="color: var(--ab-text); line-height: 1.7; margin-bottom: 20px;" data-i18n="gh_policy.career_intro">The skills developed in this course can be valuable in environments such as:</p>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_1">Public-health agencies</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_2">Ministries and government institutions</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_3">International organizations</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_4">Non-governmental organizations</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_5">Health programs</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_6">Research and policy institutions</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_7">Development organizations</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-briefcase" style="color: var(--ab-gold); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="gh_policy.career_8">Health-system management</span></li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 12 — Connection to the Master’s Program -->
    <section class="section" style="padding: 60px 0; background: white;">
        <div class="container">
            <div style="background: rgba(0, 151, 178, 0.05); border-left: 5px solid var(--ab-teal); padding: 40px; border-radius: 0 12px 12px 0; max-width: 900px; margin: 0 auto;">
                <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 20px;" data-i18n="gh_policy.connection_title">Connection to the Master’s Program</h3>
                <p style="color: var(--ab-text); line-height: 1.7; margin-bottom: 20px;" data-i18n="gh_policy.connection_p1">Global Health Policy is an elective course within the Master of Global Public Health. Students select one elective course from the options provided in the program, subject to applicable academic rules.</p>
                <p style="color: var(--ab-text); line-height: 1.7; margin-bottom: 15px;" data-i18n="gh_policy.connection_p2">Elective course options may include:</p>
                <ul style="color: var(--ab-text); line-height: 1.7; margin-bottom: 30px;">
                    <li data-i18n="gh_policy.connection_opt_1">Leadership in Global Health</li>
                    <li data-i18n="gh_policy.connection_opt_2">Applied Implementation Science (or similar)</li>
                    <li data-i18n="gh_policy.connection_opt_3">Global Health Policy</li>
                </ul>
                <a href="master-global-public-health.html" class="btn btn-outline-navy" data-i18n="gh_policy.btn_explore_master">Explore the Master of Global Public Health</a>
            </div>
        </div>
    </section>

    <!-- Section 14 — FAQ -->
    <section class="section" style="padding: 80px 0; background: var(--ab-bg);">
        <div class="container">
            <div class="section-title text-center" style="margin-bottom: 50px;">
                <h2 style="color: var(--ab-navy); font-size: 2.5rem;" data-i18n="gh_policy.faq_title">Frequently Asked Questions</h2>
            </div>
            <div class="faq-accordion" style="max-width: 800px; margin: 0 auto;">
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="gh_policy.faq_q1">Is Global Health Policy a required course?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="gh_policy.faq_a1">Global Health Policy is presented as an elective course within the Master of Global Public Health. Final course-selection rules are subject to the academic plan.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="gh_policy.faq_q2">How many credits is the course?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="gh_policy.faq_a2">The course represents 4 credits within the Master of Global Public Health.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="gh_policy.faq_q3">Is the course delivered online?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="gh_policy.faq_a3">The Master of Global Public Health is designed for online learning. Final course-delivery details will be communicated to enrolled students.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="gh_policy.faq_q4">Do I need previous policy experience?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="gh_policy.faq_a4">Previous professional policy experience is not necessarily required, but an interest in public health, health systems and global decision-making is recommended.</p>
                    </div>
                </div>
                <div class="faq-item">
                    <button class="faq-question">
                        <span data-i18n="gh_policy.faq_q5">How can I learn more about the Master’s program?</span>
                        <i class="fas fa-plus"></i>
                    </button>
                    <div class="faq-answer">
                        <p data-i18n="gh_policy.faq_a5">Visit the Master of Global Public Health program page or contact the AmeriBridge team for additional information.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

with open('global-health-policy.html', 'w', encoding='utf-8') as f:
    f.write(header_part + main_content + footer_part)
