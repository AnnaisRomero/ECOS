document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("registerForm");
    const password = document.getElementById("password");
    const confirmPassword = document.getElementById("confirm_password");
    const captchaText = document.getElementById("captchaText");
    const captchaInput = document.getElementById("captcha");

    // Generar captcha aleatorio (4 letras + 2 números)
    function generateCaptcha() {
        const chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
        let captcha = "";
        for (let i = 0; i < 6; i++) {
            captcha += chars.charAt(Math.floor(Math.random() * chars.length));
        }
        captchaText.textContent = captcha;
        return captcha;
    }

    let currentCaptcha = generateCaptcha();

    form.addEventListener("submit", (e) => {
        let valid = true;

        // Validar contraseñas iguales
        if (password.value !== confirmPassword.value) {
            alert("Las contraseñas no coinciden");
            valid = false;
        }

        // Validar fecha de nacimiento (mayor de 14 años, por ejemplo)
        const birthdate = new Date(document.getElementById("birthdate").value);
        const today = new Date();
        const age = today.getFullYear() - birthdate.getFullYear();
        if (isNaN(age) || age < 14) {
            alert("Debes tener al menos 14 años");
            valid = false;
        }

        // Validar captcha
        if (captchaInput.value.trim().toUpperCase() !== currentCaptcha) {
            alert("Captcha incorrecto");
            currentCaptcha = generateCaptcha(); // regenerar
            valid = false;
        }

        if (!valid) {
            e.preventDefault();
        }
    });
});
