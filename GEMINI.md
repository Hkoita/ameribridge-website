# AGENTS.md — AmeriBridge University Website

Agis comme un développeur web senior, expert en HTML5, CSS3, JavaScript moderne, accessibilité, performance, responsive design, SEO technique, animations web premium, ainsi qu’un UI/UX designer senior spécialisé dans les sites institutionnels haut de gamme, les plateformes éducatives en ligne et les interfaces Apple-level clean, élégantes, fluides et professionnelles.

## 1. Project Identity
Build a premium, modern, production-ready website for **AmeriBridge University**, an American online university focused on health sciences, public health, biomedical sciences, microbiology, genetics, molecular pathology, research training, professional certificates, and PhD-level research.

The site must feel like a serious American online university: credible, elegant, international, academic, modern, and trustworthy. It must not feel like a generic template, a low-cost school website, or a basic LMS interface.

## 2. Core Objective
Create the public-facing website for AmeriBridge University, not the LMS dashboard. The website must help visitors understand the university, discover programs, apply online, and trust the institution.

Primary goals:
- Present AmeriBridge University as a premium online American university.
- Promote Master, PhD, and certificate programs.
- Explain admissions clearly.
- Encourage visitors to apply online.
- Build trust through academic structure, clarity, professional visuals, and modern UX.

## 3. Brand and Visual Identity
Use AmeriBridge University branding only.

### Color system
Use CSS variables only. Do not hard-code colors repeatedly.

```css
:root {
  --ab-navy: #001F3F;
  --ab-navy-2: #07142E;
  --ab-gold: #FFC72C;
  --ab-teal: #0097B2;
  --ab-bg: #F4F6FA;
  --ab-white: #FFFFFF;
  --ab-text: #111827;
  --ab-muted: #6B7280;
  --ab-border: #E5E7EB;
  --ab-soft-gold: rgba(255, 199, 44, 0.14);
  --ab-soft-teal: rgba(0, 151, 178, 0.12);
  --ab-shadow: 0 18px 50px rgba(0, 31, 63, 0.10);
  --ab-radius: 24px;
}
```

### Logo rules
Use the uploaded AmeriBridge University logo exactly as provided.
- Do not recreate it.
- Do not distort it.
- Do not recolor it.
- Do not replace it with text.
- Do not show a broken image icon.
- Use `object-fit: contain` and enough clear space.
- Logo must be visible in the navbar, footer, and key branded sections.

## 4. Design Direction
Use a premium Apple-level clean aesthetic mixed with an American university identity.

The design must be:
- Clean, luxurious, and academic.
- Light and elegant, with deep navy sections used intentionally.
- Smooth, modern, and high-end.
- Spacious with luxury spacing.
- Highly readable.
- Mobile-first and responsive.
- Built on an 8px grid system.
- Rich in subtle motion, but never distracting.

Use:
- Soft gradients.
- Subtle glassmorphism.
- Premium card layouts.
- Thin borders.
- Rounded corners.
- Elegant shadows.
- Scroll reveal animations.
- Smooth hover effects.
- Button glow and scale effects.
- Marquee text where relevant.
- Dark navy academic sections combined with light sections.

### 4.1 Atmospheric Dark Sections (LMS & Specific Highlights)
For key technological or premium sections (like the LMS Experience), use a "Floating Premium Card" aesthetic:
- **Structure**: The section should be a large container with high `border-radius` (40px desktop, 24px mobile) integrated within the page with external shadows.
- **Background**: Deep Navy to Black-Blue linear gradient.
- **Lighting**: Add a diffuse "Top-Light" effect using a radial turquoise/teal glow (`rgba(0, 151, 178, 0.15)`) at the top of the container.
- **Atmosphere**: Use subtle glassmorphism for internal cards, soft borders (`rgba(255, 255, 255, 0.1)`), and high-contrast typography.
- **Typography**: Titles must be pure white (`#FFFFFF`) and perfectly legible against the dark background.

Avoid:
- Heavy dark UI everywhere.
- Generic template sections.
- Clutter.
- Too many colors.
- Emoji icons.
- Low-quality stock feel.
- Broken spacing.
- Text hidden by animation opacity.

## 5. Technical Rules
Build clean, production-ready code.

### HTML
- Use semantic HTML5: `<header>`, `<main>`, `<section>`, `<article>`, `<footer>`.
- Use correct heading hierarchy.
- Use descriptive alt text for images.
- Make navigation accessible.

### CSS
- Use CSS variables for all theme colors.
- Use an 8px grid.
- Use responsive fluid spacing with `clamp()` where useful.
- Keep CSS organized by sections.
- Avoid inline styles.

### JavaScript
- Keep JS clean and minimal.
- Use GSAP or CSS animations for premium motion.
- Respect `prefers-reduced-motion`.
- Ensure animations do not hide text permanently.
- FAQ accordion must work.
- Mobile menu must work.
- Smooth scroll must work.

### Performance
- Lazy-load images.
- Use optimized free images from Unsplash, Pexels, or Pixabay.
- Avoid unnecessary libraries.
- Use Iconify or FontAwesome only for icons.
- Do not use emojis as icons.

### File organization
Use a clean structure:

```txt
/index.html
/css/styles.css
/js/main.js
/images/
```

## 6. Image Direction
Use free images from Unsplash, Pexels, or Pixabay.

Image style:
- Cinematic but realistic.
- Premium academic photography.
- Online learning scenes.
- Students using laptops.
- Professors and health professionals.
- Research and laboratory environments.
- Diverse international representation.

Very important: use a mix of African, European, and American students/professionals.
The imagery must communicate: international access, online education, research, health sciences, professionalism, and trust.

Avoid overused generic business images. Avoid images that look fake, childish, or unrelated to university education.

## 7. Website Pages and Sections
Create a complete website with the following pages or page sections. If building a single-page V1, create all sections in one polished landing page with clear anchors. If building multi-page, create dedicated pages.

### 7.1 Navbar
Sticky, clean, minimal, premium.

Content:
- AmeriBridge logo.
- About Us.
- Programs.
- Admissions.
- Online Student Life.
- Research.
- Contact.
- CTA button: Apply Now.

Interactions:
- Smooth scroll.
- Mobile hamburger menu.
- Subtle blur or glass effect on scroll.
- Active hover underline or soft gold accent.

### 7.2 Hero Section
High-impact hero with premium university feel.

Headline:
**Study Without Borders. Succeed Without Limits.**

Subheadline:
AmeriBridge University provides flexible, high-quality online education for ambitious students, professionals, and researchers worldwide.

CTA buttons:
- Apply Now
- Explore Programs

Hero badges:
- 100% Online University
- Master, PhD & Certificates
- English-first, bilingual support
- Health Sciences Focus

Visual direction:
- Use a cinematic image of a diverse student studying online.
- Add a deep navy overlay for readability.
- Add subtle gold and teal light accents.
- Add premium motion/parallax, but keep text always visible.

### 7.3 Trust / Quick Stats
Create elegant stat cards:
- Online-first academic model
- Master, PhD and certificate pathways
- Health science and research focus
- International student audience
- Bilingual interface: English / French

### 7.4 Why AmeriBridge
Section explaining the value proposition:
- Flexible online learning.
- American-style academic structure.
- Health science specialization.
- Research-focused training.
- International access.
- Practical professional skills.

Use 4 to 6 premium cards with icons.

### 7.5 Programs Overview
Create a beautiful programs section with tabs or filters:
- Master Programs
- PhD Programs
- Certificate Courses

Programs to include:
1. Master of Global Public Health — 36 credits — Expected Winter 2027.
2. Master of Science in Genetics and Molecular Pathology — 36 credits / 4 semesters — Expected Winter 2028.
3. Master of Science in Microbiology — 36 credits / 4 semesters — Expected Winter 2028.
4. PhD in Health Sciences — 45 credits / minimum 3 years — Expected Winter 2027.

Each program card must include:
- Title.
- Level.
- Credits/duration.
- Format.
- Status.
- Short description.
- CTA: View Program.
- CTA: Apply Now.

### 7.6 Featured Program Detail Section
Create a highlighted section for **Master of Global Public Health**.

Content:
This interdisciplinary online program prepares graduates to address complex public health challenges through epidemiology, biostatistics, health systems, research methods, global health economy, bioethics, leadership, and applied practice.

Show:
- 36 credits.
- Online delivery.
- Core courses.
- Elective course.
- Virtual practicum.
- Research dissertation.
- Expected Winter 2027.

### 7.7 Certificate Courses Section
Create a premium grid for certificate courses.

Courses:
- AB-001-ME — Advanced English 2 — 12 weeks — 3 credits — Fall — Open.
- AB-002-ME — Advanced English 3 — 12 weeks — 3 credits — Winter — Open.
- AB-003-RM — Research Methods — 12 weeks — 4 credits — Fall — Open.
- AB-004-DA — Biostatistics and Data Analysis — 12 weeks — 4 credits — Fall — Open.
- AB-015-EP — Initiation to Epidemiology — 12 weeks — 3 credits — Summer 2027.
- AB-005-GW — Scientific and Grant Writing — 8 weeks — 4 credits — Summer 2027.
- AB-006-LG — Leadership in Global Health — 8 weeks — 4 credits — Summer 2027.
- AB-007-AI — Artificial Intelligence — 12 weeks — 4 credits — Fall 2027.
- AB-008-IC — Infection-Associated Cancer — 12 weeks — 4 credits — Spring 2027.
- AB-009-PH — Clinical Pharmacology — 12 weeks — 4 credits — Spring 2027.
- AB-010-IS — Applied Implementation Science — 12 weeks — 4 credits — Spring 2027.
- AB-011-HE — Global Health Economy — 12 weeks — 4 credits — Spring 2027.
- AB-012-HP — Global Health Policy — 12 weeks — 4 credits — Spring 2027.
- AB-013-BE — Global BioEthics — 12 weeks — 3 credits — Summer 2027.
- AB-014-MR — Initiation to Microbiology Research — 12 weeks — 3 credits — Summer 2027.

Add search/filter UI if possible.

### 7.8 Admissions Journey
Explain the admissions journey simply:
1. Choose your program.
2. Complete the online application.
3. Upload required documents.
4. Pay by card, PayPal, or bank transfer.
5. Receive admission decision.
6. Get access to the AmeriBridge LMS.

Use a premium timeline or step cards.

Required documents:
- Identity document.
- Previous degree.
- Transcripts.
- CV.
- Motivation letter.
- English level proof.
- Recommendation letter if required.
- Research proposal for PhD applicants.

### 7.9 Online Learning Experience
Create a section presenting the LMS experience:
- Video lessons.
- PDF resources.
- Assignments.
- Quizzes and exams.
- Live classes.
- Grades.
- Certificates.
- Teacher feedback.
- Student support.

Show a premium dashboard mockup or card-based preview.

### 7.10 Research and Academic Excellence
Explain the research positioning:
- Public health research.
- Health systems.
- Biomedical sciences.
- Microbiology.
- Genetics and molecular pathology.
- Implementation science.
- PhD dissertation and defense.
- Publications for PhD candidates.

### 7.11 Student Life Online
Present the online student experience:
- Flexible learning from anywhere.
- International community.
- Faculty support.
- Live academic sessions.
- Discussion forums.
- Progress tracking.
- Career-focused learning.

### 7.12 Testimonials
Use realistic testimonials with diverse names:
- Sarah Martin, France.
- Amadou Diallo, Senegal.
- Mariam Traore, Mali.
- Camille Bernard, Canada.

Make them feel authentic but not exaggerated.

### 7.13 FAQ Accordion
Must be functional and accessible.

Questions:
- Is AmeriBridge University fully online?
- What programs are available?
- What language are courses taught in?
- How do I apply?
- Can I pay by bank transfer?
- When do enrollments open?
- How are certificates and diplomas validated?
- Will I get access to an LMS?

### 7.14 CTA Banner
Create a high-impact final CTA.

Headline:
**Start your AmeriBridge journey today.**

Text:
Apply online and prepare for a flexible academic experience designed for international learners.

CTA:
Apply Now

### 7.15 Newsletter / Program Guide
Email capture:
- Get the AmeriBridge program guide.
- Email input.
- Select interest: Master / PhD / Certificate.
- CTA: Send Me the Guide.

### 7.16 Footer
Footer must include:
- Logo.
- Short university description.
- Quick links.
- Programs.
- Admissions.
- Contact.
- Social icons.
- Legal links.
- Copyright.

## 8. Content Tone
Use professional English copywriting, because AmeriBridge is an American online university. The site may include a language switch EN / FR, but the main content should be English-first.

Tone:
- Clear.
- Premium.
- Human.
- Academic.
- Reassuring.
- International.
- Benefit-driven.

Use short, strong sentences. Focus on clarity and trust.

Avoid exaggerated claims such as “world’s best university”. Avoid unverified accreditation claims.

## 9. Accessibility and UX Requirements
- Ensure high color contrast.
- Use alt text.
- Keyboard-accessible navigation.
- Visible focus states.
- Accessible accordion.
- Respect `prefers-reduced-motion`.
- Do not rely only on color to communicate status.
- Ensure all text remains visible during animations.

## 10. Motion and Effects
Use modern but controlled effects:
- Smooth scroll.
- Scroll reveal sections.
- Button glow and scale on hover.
- Subtle card lift.
- Marquee with academic keywords.
- Light parallax in hero.
- Glassmorphism on navbar or selected cards.
- Animated gradient accents.

Important:
- Animations must not break layout.
- Do not use opacity 0 in a way that keeps text hidden if JS fails.
- If using GSAP, set safe initial states and ensure content remains visible without JS.

## 11. Responsive Rules
Mobile-first.

Check all breakpoints:
- 320px mobile.
- 768px tablet.
- 1024px small desktop.
- 1440px desktop.

Requirements:
- No horizontal overflow.
- Navbar works on mobile.
- Cards stack cleanly.
- Tables become cards or scroll safely.
- Hero text remains readable.
- Buttons do not overlap.
- Images keep correct aspect ratio.

## 12. Stability Rules to Avoid Broken Layout
Before finalizing, verify:
- No overlapping sections.
- No clipped text.
- No broken image icons.
- No missing logo.
- No unreadable text on images.
- No excessive z-index conflicts.
- No navbar covering hero text.
- No animation that hides content.
- No mobile overflow.
- No duplicated IDs.
- No console errors.

If layout breaks, fix spacing, margins, padding, containers, z-index, and responsive rules before adding new features.

## 13. Output Expected
Create a visually stunning, production-ready AmeriBridge University website with clean code and organized files.

Expected output:
- `index.html`
- `css/styles.css`
- `js/main.js`
- `/images` folder references

The final result must feel like a premium American online university website, with a strong brand identity, professional design, clear academic content, smooth animations, and a reliable responsive layout.
