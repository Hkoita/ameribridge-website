document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('english-interest-form');
    if (!form) return;

    const submitBtn = form.querySelector('button[type="submit"]');
    const feedbackContainer = document.getElementById('form-feedback-container');
    const formWrapper = document.getElementById('form-fields-wrapper');
    const originalBtnText = submitBtn.innerHTML;
    
    // Get translations for loading state
    const loadingTextEn = "Sending...";
    const loadingTextFr = "Envoi en cours...";

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const currentLang = document.documentElement.lang || 'en';

        // Basic front-end validation check for required fields and honeypot
        const honeypot = form.querySelector('input[name="_gotcha"]');
        if (honeypot && honeypot.value !== '') {
            // Silently fail for spam bots
            return;
        }


        // Additional validations
        const phone = form.querySelector('input[name="phone"]').value.trim();
        if (phone.length < 5 || phone.length > 20) {
            alert(currentLang === 'fr' ? "Le numéro de téléphone semble invalide." : "The phone number appears invalid.");
            return;
        }

        const motivationField = form.querySelector('textarea[name="motivation"]');
        let motivation = motivationField.value.trim();
        // Remove basic HTML tags to prevent injection in textarea
        motivation = motivation.replace(/<[^>]*>?/gm, '');
        motivationField.value = motivation;

        if (motivation.length > 1000) {
            alert(currentLang === 'fr' ? "La motivation ne doit pas dépasser 1000 caractères." : "Motivation must not exceed 1000 characters.");
            return;
        }


        // Set Loading state
        
        submitBtn.disabled = true;
        submitBtn.innerHTML = `<i class="fas fa-spinner fa-spin"></i> ${currentLang === 'fr' ? loadingTextFr : loadingTextEn}`;
        
        // Prepare data
        const formData = new FormData(form);

        try {
            const response = await fetch(form.action, {
                method: form.method,
                body: formData,
                headers: {
                    'Accept': 'application/json'
                }
            });

            if (response.ok) {
                // Success
                form.reset();
                formWrapper.style.display = 'none';
                
                // Show success message based on language
                const titleEn = "Thank You for Your Interest";
                const msgEn = "Your request for the AmeriBridge English Program — September 2026 has been received. Our team will review your information and contact you by email, phone or WhatsApp with the next steps.";
                const btnEn = "Back to Programs";

                const titleFr = "Merci pour votre intérêt";
                const msgFr = "Votre demande concernant le programme d’anglais AmeriBridge de septembre 2026 a bien été reçue. Notre équipe examinera vos informations et vous contactera par email, téléphone ou WhatsApp pour vous communiquer les prochaines étapes.";
                const btnFr = "Retour aux Programmes";

                feedbackContainer.innerHTML = `
                    <div class="form-feedback success" role="status">
                        <h3><i class="fas fa-check-circle"></i> ${currentLang === 'fr' ? titleFr : titleEn}</h3>
                        <p>${currentLang === 'fr' ? msgFr : msgEn}</p>
                        <a href="programs.html" class="btn btn-primary" style="margin-top: 20px;">${currentLang === 'fr' ? btnFr : btnEn}</a>
                    </div>
                `;
            } else {
                // Formspree returned an error (e.g. validation error)
                throw new Error('Form submission failed.');
            }
        } catch (error) {
            // Network error or fetch error
            const errEn = "We could not submit your request. Please try again. If the problem continues, contact us at <a href='mailto:contact@ameribridge-univ.org'>contact@ameribridge-univ.org</a>.";
            const errFr = "Votre demande n’a pas pu être envoyée. Veuillez réessayer. Si le problème persiste, contactez-nous à l’adresse <a href='mailto:contact@ameribridge-univ.org'>contact@ameribridge-univ.org</a>.";
            
            feedbackContainer.innerHTML = `
                <div class="form-feedback error" role="alert">
                    <h3><i class="fas fa-exclamation-circle"></i> Error</h3>
                    <p>${currentLang === 'fr' ? errFr : errEn}</p>
                </div>
            `;
            
            // Re-enable button
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalBtnText;
        }
    });
});
