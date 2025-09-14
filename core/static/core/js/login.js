document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("form");
    form.addEventListener("submit", (e) => {
        console.log("Formulario enviado");
        // Aquí podrías validar antes de enviar
    });
});
