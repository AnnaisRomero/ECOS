// core/js/auth_modal.js
document.addEventListener("DOMContentLoaded", function () {
  const modalEl = document.getElementById("authModal");
  if (!modalEl) return;

  // Instancia Bootstrap del modal
  const modal = new bootstrap.Modal(modalEl, {
    backdrop: true,
    keyboard: true,
  });

  // URLs base (y fallback)
  const loginURL = modalEl.dataset.loginUrl || "/login/";
  const registerURL = modalEl.dataset.registerUrl || "/register/";

  // Elementos internos del modal
  const authTarget = document.getElementById("authTarget");
  const loginBtn   = document.getElementById("authLoginBtn");
  const registerBtn= document.getElementById("authRegisterBtn");

  // Estado actual del "next" y del nombre mostrado
  let currentNext = "/";
  let currentTargetName = "esta sección";

  // Cualquier enlace con .require-auth abre este modal
  const triggers = document.querySelectorAll(".require-auth");

  triggers.forEach((el) => {
    el.addEventListener("click", (e) => {
      // Evita navegar
      e.preventDefault();

      // ¿A dónde queríamos ir?
      currentNext = el.getAttribute("data-next") || "/";
      // ¿Cómo se llama el destino? (p.ej. "Publicaciones" o "Muebles")
      currentTargetName = el.getAttribute("data-target") || "esta sección";

      // Refresca textos/URLs de los botones
      if (authTarget) authTarget.textContent = currentTargetName;
      if (loginBtn)    loginBtn.setAttribute("href", `${loginURL}?next=${encodeURIComponent(currentNext)}`);
      if (registerBtn) registerBtn.setAttribute("href", `${registerURL}?next=${encodeURIComponent(currentNext)}`);

      modal.show();
    });
  });

  // Seguridad: asegura que los hrefs estén correctos justo antes de mostrar
  modalEl.addEventListener("show.bs.modal", () => {
    const next  = currentNext || "/";
    const label = currentTargetName || "esta sección";
    if (authTarget) authTarget.textContent = label;
    if (loginBtn)    loginBtn.setAttribute("href", `${loginURL}?next=${encodeURIComponent(next)}`);
    if (registerBtn) registerBtn.setAttribute("href", `${registerURL}?next=${encodeURIComponent(next)}`);
  });

  // Limpia estado al cerrar
  modalEl.addEventListener("hidden.bs.modal", () => {
    currentNext = "/";
    currentTargetName = "esta sección";
  });
});
