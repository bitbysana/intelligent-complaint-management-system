const STORAGE_KEY = "dark-mode";
const root = document.documentElement;

const applyTheme = (isDark) => {
  root.classList.toggle("dark", isDark);
  root.style.colorScheme = isDark ? "dark" : "light";
};

applyTheme(localStorage.getItem(STORAGE_KEY) === "true");

document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".light-switch");
  if (!toggle) return;

  toggle.checked = root.classList.contains("dark");

  toggle.addEventListener("change", () => {
    localStorage.setItem(STORAGE_KEY, toggle.checked);
    applyTheme(toggle.checked);
    document.dispatchEvent(new CustomEvent("darkMode"));
  });
});
