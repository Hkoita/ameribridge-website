import re

with open("js/english-interest-form.js", "r", encoding="utf-8") as f:
    content = f.read()

validation_code = """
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
"""

content = content.replace(
    """        const motivation = form.querySelector('textarea[name="motivation"]').value.trim();
        if (motivation.length > 1000) {
            alert(window.currentLang === 'fr' ? "La motivation ne doit pas dépasser 1000 caractères." : "Motivation must not exceed 1000 characters.");
            return;
        }""",
    validation_code
)

with open("js/english-interest-form.js", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated validation in js")
