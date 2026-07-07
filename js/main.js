// AmeriBridge University - Main JS

document.addEventListener('DOMContentLoaded', () => {
    // Navbar Scroll Effect
    const navbar = document.querySelector('.navbar');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });

    // Mobile Menu Toggle
    const mobileToggle = document.querySelector('.mobile-toggle');
    const navLinks = document.querySelector('.nav-links');
    
    if (mobileToggle) {
        mobileToggle.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            const icon = mobileToggle.querySelector('i');
            icon.classList.toggle('fa-bars');
            icon.classList.toggle('fa-times');
            document.body.style.overflow = navLinks.classList.contains('active') ? 'hidden' : 'auto';
        });
    }

    // Mobile Dropdowns
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        const link = item.querySelector('.nav-link');
        const dropdown = item.querySelector('.dropdown');
        
        if (dropdown && link) {
            link.addEventListener('click', (e) => {
                if (window.innerWidth <= 1100) {
                    // Check if it's a real link or just a toggle
                    const href = link.getAttribute('href');
                    if (href === '#' || href === 'javascript:void(0)') {
                        e.preventDefault();
                    }
                    
                    item.classList.toggle('open');
                    
                    // Close other dropdowns
                    navItems.forEach(otherItem => {
                        if (otherItem !== item) otherItem.classList.remove('open');
                    });
                }
            });
        }
    });

    // FAQ Accordion
    const faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(item => {
        const question = item.querySelector('.faq-question');
        if (question) {
            question.addEventListener('click', () => {
                const isActive = item.classList.contains('active');
                
                // Close all other items
                faqItems.forEach(otherItem => otherItem.classList.remove('active'));
                
                // Toggle current item
                if (!isActive) {
                    item.classList.add('active');
                }
            });
        }
    });

    // GSAP Animations
    if (typeof gsap !== 'undefined') {
        gsap.registerPlugin(ScrollTrigger);

        // Hero Content Animation
        gsap.from('.hero-content > *', {
            opacity: 0,
            y: 30,
            duration: 1,
            stagger: 0.2,
            ease: 'power3.out'
        });

        // Hero Image & Floating Cards
        if (document.querySelector('.hero-img-wrapper')) {
            gsap.from('.hero-img-wrapper', {
                opacity: 0,
                scale: 0.9,
                duration: 1.5,
                ease: 'power2.out'
            });
        }

        if (document.querySelector('.floating-card')) {
            gsap.from('.floating-card', {
                opacity: 0,
                scale: 0.5,
                duration: 1,
                stagger: 0.3,
                delay: 1,
                ease: 'back.out(1.7)'
            });
        }

        // Section Reveal - Maximum Reliability
        const revealElements = document.querySelectorAll('.why-card, .program-card, .cert-card, .timeline-item, .lms-feature, .mv-card, .value-card, .diff-card, .focus-tag, .phi-mini-card, .standard-card, .overview-card, .program-card-v2, .phd-details-card, .cert-item-premium, .comp-card, .guidance-card, .req-card, .cal-card, .condition-item, .docs-card, .process-block, .criteria-item, .tech-card, .credits-card');
        revealElements.forEach(el => {
            el.style.opacity = "1"; 
            
            gsap.from(el, {
                scrollTrigger: {
                    trigger: el,
                    start: 'top 95%',
                    toggleActions: 'play none none none'
                },
                opacity: 0,
                y: 20,
                duration: 0.5,
                ease: 'power1.out'
            });
        });

        // English Program Launch Section — Scroll reveal
        if (document.querySelector('.english-launch')) {
            const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
            if (!prefersReducedMotion) {
                gsap.fromTo('.english-launch-content',
                    { opacity: 0, y: 40 },
                    {
                        opacity: 1,
                        y: 0,
                        duration: 0.9,
                        ease: 'power2.out',
                        scrollTrigger: {
                            trigger: '.english-launch',
                            start: 'top 85%',
                            toggleActions: 'play none none none'
                        }
                    }
                );
                gsap.fromTo('.english-launch-visual',
                    { opacity: 0, x: 40 },
                    {
                        opacity: 1,
                        x: 0,
                        duration: 0.9,
                        delay: 0.15,
                        ease: 'power2.out',
                        scrollTrigger: {
                            trigger: '.english-launch',
                            start: 'top 85%',
                            toggleActions: 'play none none none'
                        }
                    }
                );
            }
        }


        // Specialized Stagger for Admissions Timeline
        if (document.querySelector('.apply-timeline')) {
            gsap.fromTo('.apply-timeline .timeline-step', 
                { opacity: 0, y: 30 },
                {
                    opacity: 1,
                    y: 0,
                    duration: 0.8,
                    stagger: 0.15,
                    ease: 'power2.out',
                    scrollTrigger: {
                        trigger: '.apply-timeline',
                        start: 'top 90%',
                        toggleActions: 'play none none none'
                    }
                }
            );
        }

        // Specialized Stagger for Premium Snapshot Cards
        if (document.querySelector('.cert-snapshot-grid-premium')) {
            gsap.fromTo('.cert-snapshot-grid-premium .reveal-item', 
                { opacity: 0, y: 30 },
                {
                    opacity: 1,
                    y: 0,
                    duration: 0.8,
                    stagger: 0.1,
                    ease: 'power3.out',
                    scrollTrigger: {
                        trigger: '.cert-snapshot-grid-premium',
                        start: 'top 90%',
                        toggleActions: 'play none none none'
                    }
                }
            );
        }

        // Conditions Toggle
        const toggleBtn = document.getElementById('toggleRequirements');
        const additionalReqs = document.getElementById('additionalReqs');
        if (toggleBtn && additionalReqs) {
            toggleBtn.addEventListener('click', (e) => {
                e.preventDefault();
                additionalReqs.classList.toggle('active');
                const icon = toggleBtn.querySelector('i');
                if (additionalReqs.classList.contains('active')) {
                    icon.style.transform = 'rotate(180deg)';
                    toggleBtn.querySelector('span').textContent = 'Hide secondary requirements';
                } else {
                    icon.style.transform = 'rotate(0deg)';
                    toggleBtn.querySelector('span').textContent = 'View all requirements';
                }
            });
        }

        // About Banner Animation
        if (document.querySelector('.about-banner-section')) {
            gsap.from('.banner-content > *', {
                opacity: 0,
                y: 30,
                duration: 1,
                stagger: 0.2,
                ease: 'power3.out'
            });

            gsap.from('.about-banner', {
                opacity: 0,
                scale: 1.05,
                duration: 1.5,
                ease: 'power2.out'
            });
        }
        
        // Stats Animation
        const statsSection = document.querySelector('.stats');
        if (statsSection) {
            const statNumbers = statsSection.querySelectorAll('.stat-number');
            const statText = statsSection.querySelector('.stat-text');
            const statLabels = statsSection.querySelectorAll('.stat-label');

            const statsTimeline = gsap.timeline({
                scrollTrigger: {
                    trigger: statsSection,
                    start: 'top 85%',
                    toggleActions: 'play none none none'
                }
            });

            statNumbers.forEach(num => {
                const target = parseInt(num.getAttribute('data-target'));
                const suffix = num.getAttribute('data-suffix') || '';
                num.innerText = '0' + suffix;

                statsTimeline.to(num, {
                    innerText: target,
                    duration: 1.5,
                    snap: { innerText: 1 },
                    textShadow: "0 0 15px rgba(255, 199, 44, 0.5)",
                    ease: 'power1.out',
                    onUpdate: function() {
                        num.innerText = Math.ceil(num.innerText) + suffix;
                    }
                }, 0);

                statsTimeline.to(num, {
                    textShadow: "0 0 0px rgba(255, 199, 44, 0)",
                    duration: 0.5
                }, 1.5);
            });

            if (statText) {
                statsTimeline.from(statText, {
                    opacity: 0,
                    scale: 0.8,
                    duration: 1,
                    ease: 'power2.out'
                }, 0.5);
            }

            statsTimeline.from(statLabels, {
                opacity: 0,
                y: 10,
                duration: 0.6,
                stagger: 0.1,
                ease: 'power2.out'
            }, 0.8);
        }
    }

    // Smooth Scroll for Navigation
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            if (href !== '#' && href.startsWith('#')) {
                const target = document.querySelector(href);
                if (target) {
                    e.preventDefault();
                    window.scrollTo({
                        top: target.offsetTop - 80,
                        behavior: 'smooth'
                    });
                    
                    // Close mobile menu if open
                    const navLinks = document.querySelector('.nav-links');
                    const mobileToggle = document.querySelector('.mobile-toggle');
                    if (navLinks && navLinks.classList.contains('active')) {
                        navLinks.classList.remove('active');
                        const icon = mobileToggle.querySelector('i');
                        icon.classList.add('fa-bars');
                        icon.classList.remove('fa-times');
                        document.body.style.overflow = 'auto';
                    }
                }
            }
        });
    });

    // Dynamic Keyword Rotation
    const dynamicKeyword = document.getElementById('dynamic-keyword');
    if (dynamicKeyword) {
        const keywords = ['Global Learners', 'Health Leaders', 'Researchers', 'Online Professionals', 'Future Experts'];
        let currentIndex = 0;
        let isAnimating = false;
        const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

        if (!prefersReducedMotion) {
            setInterval(() => {
                if (isAnimating) return;
                isAnimating = true;
                dynamicKeyword.classList.add('keyword-exit');
                
                setTimeout(() => {
                    currentIndex = (currentIndex + 1) % keywords.length;
                    dynamicKeyword.textContent = keywords[currentIndex];
                    dynamicKeyword.classList.remove('keyword-exit');
                    dynamicKeyword.classList.add('keyword-entry');
                    void dynamicKeyword.offsetWidth;
                    dynamicKeyword.classList.remove('keyword-entry');
                    
                    setTimeout(() => {
                        isAnimating = false;
                    }, 400);
                }, 400);
            }, 3000);
        }
    }
});
