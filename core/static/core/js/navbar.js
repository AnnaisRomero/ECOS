// core/js/navbar.js
document.addEventListener("DOMContentLoaded", function () {
  // Enlaces que requieren auth (caso "Publicaciones" cuando NO hay sesión)
  const authLinks = document.querySelectorAll(".require-auth-pubs");
  if (!authLinks.length) return;

  const modalEl = document.getElementById("authModal");
  const modal = new bootstrap.Modal(modalEl);

  const loginURL = modalEl.dataset.loginUrl;
  const registerURL = modalEl.dataset.registerUrl;

  const authTarget = document.getElementById("authTarget");
  const loginBtn = document.getElementById("authLoginBtn");
  const registerBtn = document.getElementById("authRegisterBtn");

  authLinks.forEach((el) => {
    el.addEventListener("click", (e) => {
      e.preventDefault();

      // next: a dónde queríamos ir (por defecto, publicaciones)
      const nextUrl = el.getAttribute("data-next") || "/";
      authTarget.textContent = "Publicaciones";

      loginBtn.href = `${loginURL}?next=${encodeURIComponent(nextUrl)}`;
      registerBtn.href = `${registerURL}?next=${encodeURIComponent(nextUrl)}`;

      modal.show();
    });
  });
});
