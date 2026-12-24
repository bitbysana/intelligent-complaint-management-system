document.addEventListener("DOMContentLoaded", () => {
  const INTERVAL = 5000;

  const container = document.querySelector(".carousel-container");
  if (!container) return;

  const track = container.querySelector(".carousel-slides");
  const total = container.querySelectorAll(".carousel-slide").length;

  let current = 0;
  let timer = null;

  const goTo = (index) => {
    current = (index + total) % total;
    track.style.transform = `translateX(-${current * 100}%)`;
  };

  const pause = () => clearInterval(timer);

  const play = () => {
    pause();
    timer = setInterval(() => goTo(current + 1), INTERVAL);
  };

  container.querySelector(".arrow-prev").addEventListener("click", () => goTo(current - 1));
  container.querySelector(".arrow-next").addEventListener("click", () => goTo(current + 1));
  container.addEventListener("mouseenter", pause);
  container.addEventListener("mouseleave", play);

  play();
});
