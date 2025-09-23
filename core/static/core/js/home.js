document.addEventListener("DOMContentLoaded", function () {
  const gatedLinks = document.querySelectorAll(".require-auth");
  if (!gatedLinks.length) return;

  const modalEl = document.getElementById("authModal");
  const modal = new bootstrap.Modal(modalEl);

  // URLs provenientes de data-attrs del modal (definidas en el template)
  const loginURL = modalEl.dataset.loginUrl;
  const registerURL = modalEl.dataset.registerUrl;
  const publicacionesURL = modalEl.dataset.publicacionesUrl;

  const catLabel = document.getElementById("catLabel");
  const loginBtn = document.getElementById("loginBtn");
  const registerBtn = document.getElementById("registerBtn");

  gatedLinks.forEach((el) => {
    el.addEventListener("click", (e) => {
      e.preventDefault();
      const cat = el.getAttribute("data-category") || "";
      catLabel.textContent = cat.charAt(0).toUpperCase() + cat.slice(1);

      const nextUrl = `${publicacionesURL}?cat=${encodeURIComponent(cat)}`;
      loginBtn.href = `${loginURL}?next=${encodeURIComponent(nextUrl)}`;
      registerBtn.href = `${registerURL}?next=${encodeURIComponent(nextUrl)}`;

      modal.show();
    });
  });
});
