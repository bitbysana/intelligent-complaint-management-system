document.addEventListener("DOMContentLoaded", () => {
  const header = document.getElementById("header");
  const logo = document.getElementById("logoimage");
  const toggle = document.getElementById("t-b-n");
  const icon = toggle.querySelector("i");
  const menu = document.getElementById("mobileMenu");
  const track = document.querySelector(".p-bar");
  const progress = document.querySelector(".filled");

  let lastScroll = 0;

  const setMenu = (open) => {
    menu.classList.toggle("open", open);
    icon.classList.toggle("bi-x", open);
    icon.classList.toggle("bi-list", !open);
  };

  const onScroll = () => {
    const scroll = window.scrollY;
    const height = document.documentElement.scrollHeight - window.innerHeight;
    const scrolled = scroll > 0;
    const hidden = scrolled && scroll > lastScroll;

    header.classList.toggle("is-scrolled", scrolled);
    header.classList.toggle("is-hidden", hidden);
    track.style.marginTop = hidden ? "0px" : "55px";
    logo.src = scrolled ? logo.dataset.scrolled : logo.dataset.top;
    progress.style.width = `${height > 0 ? (scroll / height) * 100 : 0}%`;

    lastScroll = scroll;
    setMenu(false);
  };

  toggle.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
  menu.addEventListener("click", (event) => event.target.closest("a") && setMenu(false));
  window.addEventListener("scroll", onScroll, { passive: true });

  if (window.scrollY > 0) onScroll();
});
