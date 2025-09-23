document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("registerForm");
    const passwordField = document.getElementById("password");
    const confirmPasswordField = document.getElementById("confirm_password");
    const birthdateField = document.getElementById("birthdate");
    const errorsDiv = document.getElementById("formErrors");

    function showErrors(messages) {
        errorsDiv.style.display = "block";
        if (Array.isArray(messages)) {
            errorsDiv.innerHTML = messages.map(m => "<div>" + m + "</div>").join("");
        } else {
            errorsDiv.innerText = messages;
        }
    }

    function clearErrors() {
        errorsDiv.style.display = "none";
        errorsDiv.innerHTML = "";
    }

    form.addEventListener("submit", async function (e) {
        e.preventDefault();
        clearErrors();

        // validaciones cliente
        const password = passwordField.value.trim();
        const confirmPassword = confirmPasswordField.value.trim();

        if (password !== confirmPassword) {
            showErrors("Las contraseñas no coinciden.");
            return;
        }

        // validar edad mínima 14 años
        const birthdateVal = birthdateField.value;
        if (!birthdateVal) {
            showErrors("Ingrese fecha de nacimiento.");
            return;
        }
        const birthdate = new Date(birthdateVal);
        const today = new Date();
        let age = today.getFullYear() - birthdate.getFullYear();
        const m = today.getMonth() - birthdate.getMonth();
        if (m < 0 || (m === 0 && today.getDate() < birthdate.getDate())) {
            age--;
        }
        if (isNaN(age) || age < 14) {
            showErrors("Debes tener al menos 14 años.");
            return;
        }

        // preparar FormData (incluye el campo csrfmiddlewaretoken automáticamente)
        const formData = new FormData(form);

        // obtener token CSRF desde el input oculto (está en el form por {% csrf_token %})
        const csrfInput = form.querySelector("input[name='csrfmiddlewaretoken']");
        const csrfToken = csrfInput ? csrfInput.value : null;

        try {
            const response = await fetch(form.action, {
                method: "POST",
                body: formData,
                headers: csrfToken ? { "X-CSRFToken": csrfToken } : {},
            });

            const json = await response.json().catch(() => null);

            if (response.ok) {
                // redirigir al login; URL tomada del atributo data-login-url del form
                const loginUrl = form.dataset.loginUrl || "/login/";
                window.location.href = loginUrl;
            } else {
                // mostrar errores devueltos por el backend
                if (json && json.error) {
                    showErrors(json.error);
                } else if (json && json.errors) {
                    showErrors(json.errors);
                } else {
                    showErrors("Error al registrar usuario. Revisa la consola.");
                }
                console.error("Registro error:", response.status, json);
            }
        } catch (err) {
            console.error("Error de red:", err);
            showErrors("Error de conexión. Intenta de nuevo.");
        }
    });
});
