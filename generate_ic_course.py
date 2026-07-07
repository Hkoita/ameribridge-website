import re
import json

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Infection-Associated Cancer | AmeriBridge University</title>
    <meta name="description" content="Explore the AmeriBridge Infection-Associated Cancer course focused on infectious agents, carcinogenesis, epidemiology, prevention and global public-health strategies.">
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
                    <a href="programs.html" class="nav-link active" data-i18n="nav.programs">Programs <i class="fas fa-chevron-down"></i></a>
                    <div class="dropdown">
                        <a href="programs.html#graduate" class="dropdown-link">Master Programs</a>
                        <a href="programs.html#doctoral" class="dropdown-link">PhD in Health Sciences</a>
                        <a href="programs.html#courses-professional-certificates" class="dropdown-link">Courses / Professional Certificates</a>
                    </div>
                </li>
                <li class="nav-item">
                    <a href="admissions.html" class="nav-link" data-i18n="nav.admissions">Admissions <i class="fas fa-chevron-down"></i></a>
                    <div class="dropdown">
                        <a href="admissions.html#overview" class="dropdown-link">Admission Process</a>
                        <a href="admissions.html#requirements" class="dropdown-link">Requirements</a>
                        <a href="admissions.html#tuition" class="dropdown-link">Tuition & Fees</a>
                        <a href="english-program-september-2026.html#interest-form" class="dropdown-link">Apply Online</a>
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
                <li class="nav-item"><a href="index.html#contact" class="nav-link" data-i18n="nav.contact">Contact</a></li>
                <!-- Mobile Only Actions -->
                <li class="nav-item mobile-only"><a href="#" class="nav-link" data-i18n="nav.studentLogin">Student Login</a></li>
                <li class="nav-item mobile-only"><a href="#" class="nav-link lang-switch">Language: EN / FR</a></li>
                <li class="nav-item mobile-only" style="padding: 20px 0;">
                    <a href="english-program-september-2026.html#interest-form" class="btn btn-primary" style="width: 100%;" data-i18n="nav.apply">Apply Now</a>
                </li>
            </ul>

            <div class="nav-actions">
                <a href="#" class="lang-switch">EN / FR</a>
                <a href="#" class="nav-link" data-i18n="nav.studentLogin">Student Login</a>
                <a href="english-program-september-2026.html#interest-form" class="btn btn-primary" data-i18n="nav.apply">Apply Now</a>
                <div class="mobile-toggle">
                    <i class="fas fa-bars"></i>
                </div>
            </div>
        </div>
    </nav>

    <!-- Breadcrumb -->
    <div style="background: var(--ab-bg); padding: 15px 0; border-bottom: 1px solid var(--ab-border); margin-top: 104px;">
        <div class="container">
            <p style="font-size: 0.9rem; color: var(--ab-muted); margin: 0;">
                <a href="index.html" style="color: var(--ab-navy); text-decoration: none;" data-i18n="nav.home">Home</a> / 
                <a href="programs.html" style="color: var(--ab-navy); text-decoration: none;" data-i18n="nav.programs">Programs</a> / 
                <a href="programs.html#courses-professional-certificates" style="color: var(--ab-navy); text-decoration: none;" data-i18n="ic_course.breadcrumb_certs">Courses / Professional Certificates</a> / 
                <span style="font-weight: 600;">Infection-Associated Cancer</span>
            </p>
        </div>
    </div>

    <!-- Section 1 — Hero -->
    <header class="cert-hero" style="background: linear-gradient(135deg, var(--ab-navy-2) 0%, var(--ab-navy) 100%); padding: 80px 0;">
        <div class="container">
            <div class="hero-flex" style="display: flex; gap: 50px; align-items: center; flex-wrap: wrap;">
                <div class="hero-content-left" style="color: white; flex: 1; min-width: 300px;">
                    <div class="hero-badge" style="display: inline-flex; padding: 6px 12px; background: rgba(255,199,44,0.15); color: var(--ab-gold); border-radius: 20px; font-weight: 700; font-size: 0.8rem; margin-bottom: 20px; border: 1px solid rgba(255,199,44,0.3);" data-i18n="ic_course.hero_badge">HEALTH SCIENCE COURSE</div>
                    <h1 style="color: var(--ab-white); font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 20px;">Infection-Associated Cancer</h1>
                    <p class="lead" style="color: rgba(255,255,255,0.9); font-size: 1.25rem; font-weight: 500; margin-bottom: 15px;" data-i18n="ic_course.hero_subtitle">Explore how persistent infections contribute to cancer development, prevention and global public-health challenges.</p>
                    <p style="color: rgba(255,255,255,0.7); font-size: 1.1rem; margin-bottom: 30px;" data-i18n="ic_course.hero_intro">Infection-Associated Cancer examines the biological, epidemiological and public-health relationships between infectious agents and cancer.</p>
                    
                    <div class="cta-btns" style="display: flex; gap: 15px; flex-wrap: wrap;">
                        <a href="english-program-september-2026.html#interest-form" class="btn btn-primary" data-i18n="ic_course.btn_apply">Apply Now</a>
                        <a href="#course-overview" class="btn btn-outline-white" data-i18n="ic_course.btn_details">View Course Details</a>
                    </div>
                </div>

                <div class="hero-visual-right" style="flex: 1; min-width: 300px;">
                    <div class="phd-visual-card" style="box-shadow: 0 30px 60px rgba(0, 31, 63, 0.3); border-radius: var(--ab-radius); overflow: hidden;">
                        <img src="images/master_public_health.png" alt="Health Science Research" class="program-hero-img" style="width: 100%; height: 100%; object-fit: cover;">
                    </div>
                </div>
            </div>
        </div>
    </header>

    <!-- Section 2 — Informations Principales -->
    <section class="snapshot-section" style="padding: 60px 0; background: var(--ab-bg);">
        <div class="container">
            <div class="cert-snapshot-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 20px;">
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-book-medical" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="ic_course.info_course_label">Course</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;">Infection-Associated Cancer</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-microscope" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="ic_course.info_category_label">Category</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="ic_course.info_category">Health Science</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="far fa-clock" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="ic_course.info_duration_label">Duration</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="ic_course.info_duration">12 weeks</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-medal" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="ic_course.info_credits_label">Credits</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="ic_course.info_credits">4 credits</p>
                </div>
                <div class="cert-snapshot-item" style="background: white; padding: 30px; border-radius: var(--ab-radius); text-align: center; box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <i class="fas fa-laptop" style="font-size: 2rem; color: var(--ab-teal); margin-bottom: 15px;"></i>
                    <span style="display: block; font-size: 0.9rem; color: var(--ab-muted); text-transform: uppercase; letter-spacing: 1px;" data-i18n="ic_course.info_format_label">Learning Format</span>
                    <p style="font-size: 1.2rem; font-weight: 700; color: var(--ab-navy); margin-top: 5px;" data-i18n="ic_course.info_format">Online</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Section 3 — Course Overview -->
    <section id="course-overview" class="section" style="padding: 80px 0; background: white; scroll-margin-top: 120px;">
        <div class="container">
            <div style="max-width: 800px; margin: 0 auto; text-align: center;">
                <h2 style="color: var(--ab-navy); font-size: 2.5rem; margin-bottom: 30px;" data-i18n="ic_course.overview_title">Course Overview</h2>
                <p style="font-size: 1.15rem; color: var(--ab-text); line-height: 1.8; margin-bottom: 20px;" data-i18n="ic_course.overview_p1">Infection-Associated Cancer introduces learners to the ways in which selected infectious agents can contribute to cancer development through persistent infection, chronic inflammation, immune-system changes and alterations in cellular processes.</p>
                <p style="font-size: 1.15rem; color: var(--ab-text); line-height: 1.8;" data-i18n="ic_course.overview_p2">The course combines biological mechanisms, epidemiological evidence and public-health strategies to examine prevention, early detection and control of infection-related cancers.</p>
            </div>
        </div>
    </section>

    <!-- Grid Layout Section for Why It Matters & What You Will Develop -->
    <section class="section" style="padding: 60px 0; background: var(--ab-bg);">
        <div class="container">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 40px;">
                <!-- Why This Topic Matters -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="ic_course.why_title">Why This Topic Matters</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-shield-alt" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.why_1">The preventable fraction of infection-related cancers</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-syringe" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.why_2">The importance of vaccination programs</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-search-plus" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.why_3">The critical role of early screening</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-globe-africa" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.why_4">Geographic disparities in cancer burden</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-file-medical-alt" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.why_5">The necessity for public-health prevention policies</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-book-reader" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.why_6">The value of epidemiological research</span></li>
                    </ul>
                </div>

                <!-- What You Will Develop -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="ic_course.obj_title">What You Will Develop</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-brain" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.obj_1">Understanding of infection-related carcinogenesis</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-viruses" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.obj_2">Recognition of major infectious agents associated with cancer</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-chart-line" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.obj_3">Interpretation of epidemiological patterns</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-hands-helping" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.obj_4">Understanding of prevention strategies</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-balance-scale" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.obj_5">Analysis of global health disparities</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-users" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.obj_6">Understanding of public-health interventions</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-bullhorn" style="color: var(--ab-teal); font-size: 1.2rem; margin-top: 3px;"></i><span data-i18n="ic_course.obj_7">Communication of prevention messages</span></li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <!-- Detailed Sections -->
    <section class="section" style="padding: 60px 0; background: white;">
        <div class="container" style="max-width: 900px; margin: 0 auto;">
            
            <!-- Key Infectious Agents -->
            <div style="margin-bottom: 60px;">
                <h3 style="color: var(--ab-navy); font-size: 2rem; margin-bottom: 20px;" data-i18n="ic_course.agents_title">Key Infectious Agents</h3>
                <p style="font-size: 1.1rem; color: var(--ab-text); margin-bottom: 20px;" data-i18n="ic_course.agents_intro">The course explores the epidemiological links between cancer risk and several agents, including:</p>
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 15px;">
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-virus" style="color: var(--ab-teal); margin-right: 10px;"></i> Human papillomavirus
                    </div>
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-virus" style="color: var(--ab-teal); margin-right: 10px;"></i> Hepatitis B virus
                    </div>
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-virus" style="color: var(--ab-teal); margin-right: 10px;"></i> Hepatitis C virus
                    </div>
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-virus" style="color: var(--ab-teal); margin-right: 10px;"></i> Epstein-Barr virus
                    </div>
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-bacterium" style="color: var(--ab-teal); margin-right: 10px;"></i> Helicobacter pylori
                    </div>
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-virus" style="color: var(--ab-teal); margin-right: 10px;"></i> Human T-cell lymphotropic virus type 1
                    </div>
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-virus" style="color: var(--ab-teal); margin-right: 10px;"></i> Kaposi sarcoma-associated herpesvirus
                    </div>
                    <div style="background: var(--ab-bg); padding: 20px; border-radius: 12px; border: 1px solid var(--ab-border);">
                        <i class="fas fa-bug" style="color: var(--ab-teal); margin-right: 10px;"></i> Selected parasites associated with cancer risk
                    </div>
                </div>
            </div>

            <!-- Biological Mechanisms -->
            <div style="margin-bottom: 60px;">
                <h3 style="color: var(--ab-navy); font-size: 2rem; margin-bottom: 20px;" data-i18n="ic_course.mech_title">How Infections May Contribute to Cancer</h3>
                <ul style="list-style: none; padding: 0;">
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.mech_1">Persistent infection</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.mech_2">Chronic inflammation</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.mech_3">Immune evasion</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.mech_4">Disruption of cellular regulation</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.mech_5">Genetic and epigenetic changes</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.mech_6">Tissue damage and regeneration</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.mech_7">Interaction with environmental and host factors</span></li>
                </ul>
            </div>

            <!-- Epidemiology and Global Burden -->
            <div style="margin-bottom: 60px;">
                <h3 style="color: var(--ab-navy); font-size: 2rem; margin-bottom: 20px;" data-i18n="ic_course.epi_title">Epidemiology and Global Burden</h3>
                <p style="font-size: 1.1rem; color: var(--ab-text); margin-bottom: 15px;" data-i18n="ic_course.epi_desc">This topic examines the global impact of infection-related cancers by exploring:</p>
                <ul style="list-style: none; padding: 0;">
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.epi_1">Variation between regions</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.epi_2">Differences according to health systems</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.epi_3">The influence of access to vaccination and screening</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.epi_4">Economic disparities</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.epi_5">Conditions of access to diagnosis</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.epi_6">The importance of surveillance and public-health priorities</span></li>
                </ul>
            </div>

            <!-- Prevention and Public Health -->
            <div style="margin-bottom: 60px;">
                <h3 style="color: var(--ab-navy); font-size: 2rem; margin-bottom: 20px;" data-i18n="ic_course.prev_title">Prevention and Public Health</h3>
                <ul style="list-style: none; padding: 0; margin-bottom: 20px;">
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.prev_1">Vaccination where available</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.prev_2">Infection prevention</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.prev_3">Screening and early detection</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.prev_4">Treatment of certain chronic infections where appropriate</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.prev_5">Health education and surveillance</span></li>
                    <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-caret-right" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.prev_6">Access to care, public-health policy and reduction of health inequalities</span></li>
                </ul>
                <div style="background: rgba(255,199,44,0.1); border-left: 4px solid var(--ab-gold); padding: 15px 20px; border-radius: 0 8px 8px 0; margin-top: 20px;">
                    <p style="margin: 0; font-size: 0.95rem; font-weight: 600; color: var(--ab-navy);" data-i18n="ic_course.med_warning">This course provides educational information and does not replace professional medical advice, diagnosis or treatment.</p>
                </div>
            </div>

            <!-- Course Content -->
            <div style="margin-bottom: 60px;">
                <h3 style="color: var(--ab-navy); font-size: 2rem; margin-bottom: 20px;" data-i18n="ic_course.content_title">Course Content</h3>
                <div style="background: var(--ab-bg); padding: 30px; border-radius: var(--ab-radius); border: 1px solid var(--ab-border);">
                    <ol style="margin: 0; padding-left: 20px; font-size: 1.1rem; color: var(--ab-text);">
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_1">Introduction to Infection-Associated Cancer</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_2">Principles of Carcinogenesis</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_3">Persistent Infection and Chronic Inflammation</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_4">Viral Agents Associated with Cancer</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_5">Bacterial and Parasitic Associations</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_6">Epidemiology and Global Distribution</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_7">Prevention through Vaccination</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_8">Screening and Early Detection</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_9">Public-Health Interventions</li>
                        <li style="margin-bottom: 10px;" data-i18n="ic_course.mod_10">Research, Surveillance and Emerging Challenges</li>
                    </ol>
                    <p style="margin-top: 20px; font-size: 0.9rem; color: var(--ab-muted); font-style: italic;" data-i18n="ic_course.content_note">Course topics may be adjusted according to the final academic plan and instructional requirements.</p>
                </div>
            </div>

            <!-- Grid Layout for Experience & Activities -->
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 40px; margin-bottom: 60px;">
                <!-- Learning Experience -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="ic_course.exp_title">Learning Experience</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.exp_1">Guided scientific readings</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.exp_2">Epidemiological case studies</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.exp_3">Analysis of prevention strategies</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.exp_4">Interpretation of research evidence</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.exp_5">Public-health discussions and written assignments</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-check" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.exp_6">Individual or collaborative activities with instructor feedback</span></li>
                    </ul>
                </div>

                <!-- Possible Activities -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="ic_course.act_title">Possible Learning and Assessment Activities</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-tasks" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.act_1">Analysis of scientific articles</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-tasks" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.act_2">Case-study reviews</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-tasks" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.act_3">Epidemiological interpretation</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-tasks" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.act_4">Prevention-program analysis</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-tasks" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.act_5">Presentation of a public-health strategy</span></li>
                        <li style="margin-bottom: 15px; display: flex; gap: 15px;"><i class="fas fa-tasks" style="color: var(--ab-teal); margin-top: 3px;"></i><span data-i18n="ic_course.act_6">Short research or policy brief</span></li>
                    </ul>
                    <p style="margin-top: 15px; font-size: 0.9rem; color: var(--ab-muted); font-style: italic;" data-i18n="ic_course.act_note">Final modalities will be confirmed in the official syllabus.</p>
                </div>
            </div>

            <!-- Audience & Relevance -->
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 40px; margin-bottom: 60px;">
                <!-- Who Is This Course For -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="ic_course.who_title">Who Is This Course For?</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-user-graduate" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.who_1">Public-health and health-science students</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-user-md" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.who_2">Medical and biomedical professionals</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-vial" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.who_3">Epidemiology students and researchers</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-briefcase-medical" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.who_4">Prevention-program staff</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-building" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.who_5">Health-policy professionals</span></li>
                    </ul>
                </div>

                <!-- Professional Relevance -->
                <div style="background: white; padding: 40px; border-radius: var(--ab-radius); box-shadow: var(--ab-shadow); border: 1px solid var(--ab-border);">
                    <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 25px;" data-i18n="ic_course.rel_title">Professional Relevance</h3>
                    <ul style="list-style: none; padding: 0;">
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-briefcase" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.rel_1">Public-health programs and non-governmental organizations</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-briefcase" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.rel_2">Cancer and infectious-disease prevention</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-briefcase" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.rel_3">Epidemiology and research</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-briefcase" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.rel_4">Health education</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-briefcase" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.rel_5">Policy and program planning</span></li>
                        <li style="margin-bottom: 12px; font-size: 1.1rem; display: flex; gap: 10px;"><i class="fas fa-briefcase" style="color: var(--ab-teal); margin-top: 5px;"></i> <span data-i18n="ic_course.rel_6">International health initiatives</span></li>
                    </ul>
                </div>
            </div>
            
            <!-- Certificate Information -->
            <div style="background: var(--ab-bg); padding: 40px; border-radius: var(--ab-radius); border: 1px solid var(--ab-border); margin-bottom: 60px; text-align: center;">
                <h3 style="color: var(--ab-navy); font-size: 1.8rem; margin-bottom: 15px;" data-i18n="ic_course.cert_title">Certificate Information</h3>
                <p style="font-size: 1.1rem; color: var(--ab-text); margin: 0;" data-i18n="ic_course.cert_info">Information regarding course completion recognition or professional certification will be communicated by the AmeriBridge team before enrollment.</p>
            </div>

            <!-- FAQ Accordion -->
            <div style="margin-bottom: 60px;">
                <h3 style="color: var(--ab-navy); font-size: 2rem; margin-bottom: 30px; text-align: center;" data-i18n="ic_course.faq_title">Course FAQ</h3>
                <div class="faq-accordion">
                    <div class="faq-item">
                        <button class="faq-question">
                            <span data-i18n="ic_course.faq_q1">What is infection-associated cancer?</span>
                            <i class="fas fa-chevron-down"></i>
                        </button>
                        <div class="faq-answer">
                            <p data-i18n="ic_course.faq_a1">The term refers to cancers whose development may be influenced by persistent infection with certain viruses, bacteria or parasites.</p>
                        </div>
                    </div>
                    <div class="faq-item">
                        <button class="faq-question">
                            <span data-i18n="ic_course.faq_q2">Is this a medical treatment course?</span>
                            <i class="fas fa-chevron-down"></i>
                        </button>
                        <div class="faq-answer">
                            <p data-i18n="ic_course.faq_a2">No. The course is educational and focuses on biological mechanisms, epidemiology, prevention and public-health strategies.</p>
                        </div>
                    </div>
                    <div class="faq-item">
                        <button class="faq-question">
                            <span data-i18n="ic_course.faq_q3">Does the course provide medical advice?</span>
                            <i class="fas fa-chevron-down"></i>
                        </button>
                        <div class="faq-answer">
                            <p data-i18n="ic_course.faq_a3">No. The course does not replace professional medical advice, diagnosis or treatment.</p>
                        </div>
                    </div>
                    <div class="faq-item">
                        <button class="faq-question">
                            <span data-i18n="ic_course.faq_q4">Is the course online?</span>
                            <i class="fas fa-chevron-down"></i>
                        </button>
                        <div class="faq-answer">
                            <p data-i18n="ic_course.faq_a4">The course is presented as an online learning experience. Final delivery details will be communicated before enrollment.</p>
                        </div>
                    </div>
                    <div class="faq-item">
                        <button class="faq-question">
                            <span data-i18n="ic_course.faq_q5">Who can take this course?</span>
                            <i class="fas fa-chevron-down"></i>
                        </button>
                        <div class="faq-answer">
                            <p data-i18n="ic_course.faq_a5">The course may be relevant to learners and professionals interested in public health, epidemiology, infectious diseases, cancer prevention and biomedical research.</p>
                        </div>
                    </div>
                    <div class="faq-item">
                        <button class="faq-question">
                            <span data-i18n="ic_course.faq_q6">Will a certificate be awarded?</span>
                            <i class="fas fa-chevron-down"></i>
                        </button>
                        <div class="faq-answer">
                            <p data-i18n="ic_course.faq_a6">Information regarding course completion recognition or professional certification will be communicated by the AmeriBridge team before enrollment.</p>
                        </div>
                    </div>
                </div>
            </div>

            <div style="text-align: center;">
                <a href="english-program-september-2026.html#interest-form" class="btn btn-primary" style="padding: 15px 40px; font-size: 1.1rem;" data-i18n="ic_course.btn_apply_footer">Apply Now</a>
                <a href="programs.html#courses-professional-certificates" class="btn btn-outline" style="padding: 15px 40px; font-size: 1.1rem; margin-left: 15px;" data-i18n="ic_course.btn_back">Back to Courses</a>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-about">
                    <img src="images/Logo Blanc AmeriBridge University.png" alt="AmeriBridge University" class="footer-logo">
                    <p data-i18n="footer.about">AmeriBridge University provides premium online education, fostering global connectivity and academic excellence for students worldwide.</p>
                </div>
                <div class="footer-links">
                    <h4 data-i18n="footer.quickLinks">Quick Links</h4>
                    <ul>
                        <li><a href="about.html" data-i18n="footer.aboutUs">About Us</a></li>
                        <li><a href="programs.html" data-i18n="footer.programs">Programs</a></li>
                        <li><a href="admissions.html" data-i18n="footer.admissions">Admissions</a></li>
                        <li><a href="contact.html" data-i18n="footer.contact">Contact</a></li>
                    </ul>
                </div>
                <div class="footer-links">
                    <h4 data-i18n="footer.programsTitle">Programs</h4>
                    <ul>
                        <li><a href="programs.html#graduate" data-i18n="footer.master">Master Programs</a></li>
                        <li><a href="programs.html#doctoral" data-i18n="footer.phd">PhD in Health Sciences</a></li>
                        <li><a href="programs.html#courses-professional-certificates" data-i18n="footer.certificates">Courses / Professional Certificates</a></li>
                    </ul>
                </div>
                <div class="footer-contact">
                    <h4 data-i18n="footer.contactTitle">Contact Us</h4>
                    <ul>
                        <li><i class="fas fa-envelope"></i> contact@ameribridge.org</li>
                        <li><i class="fas fa-map-marker-alt"></i> United States</li>
                    </ul>
                    <div class="social-icons" style="margin-top: 15px;">
                        <a href="#"><i class="fab fa-linkedin"></i></a>
                        <a href="#"><i class="fab fa-twitter"></i></a>
                        <a href="#"><i class="fab fa-facebook"></i></a>
                    </div>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2026 AmeriBridge University. All rights reserved.</p>
                <div class="legal-links">
                    <a href="privacy-policy.html" data-i18n="footer.privacy">Privacy Policy</a>
                    <a href="#" data-i18n="footer.terms">Terms of Use</a>
                </div>
            </div>
        </div>
    </footer>

    <!-- Scripts -->
    <script src="js/i18n.js"></script>
    <script src="js/main.js"></script>
</body>
</html>
"""

with open("infection-associated-cancer.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated infection-associated-cancer.html")
