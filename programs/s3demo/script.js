const menuButton = document.querySelector(".menu-toggle");
const nav = document.querySelector(".nav");

if (menuButton && nav) {
  menuButton.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    menuButton.setAttribute("aria-expanded", String(open));
  });
}

function handleSubmit(form, successMessage) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const button = form.querySelector('button[type="submit"]');
    const original = button.innerHTML;
    button.textContent = "Submitted successfully";
    button.disabled = true;
    form.reset();
    setTimeout(() => {
      button.innerHTML = original;
      button.disabled = false;
      alert(successMessage);
    }, 350);
  });
}

const contactForm = document.querySelector("#contact-form");
if (contactForm) {
  handleSubmit(contactForm, "Thank you. The admissions team will contact you shortly.");
}

const signupForm = document.querySelector("#signup-form");
if (signupForm) {
  handleSubmit(signupForm, "Your interest has been registered. Welcome to IIHMR Bangalore.");
}
