document.addEventListener("DOMContentLoaded", () => {
  const sections = document.querySelectorAll("section");

  sections.forEach(sec => {
    sec.classList.add("visible");
  });

  const header = document.querySelector('.header');
  window.addEventListener('scroll', () => {
    if (window.scrollY > 10) {
      header.style.background = 'rgba(255, 102, 102, 0.4)';
      header.style.boxShadow = '0 4px 12px rgba(255, 102, 102, 0.4)';
      header.style.borderBottomColor = 'rgba(255, 102, 102, 0.5)';
    } else {
      header.style.background = 'rgba(255, 102, 102, 0.6)';
      header.style.boxShadow = '0 3px 7px rgba(255, 102, 102, 0.3)';
      header.style.borderBottomColor = 'rgba(255, 102, 102, 0.7)';
    }
  });

  // Slideshow
  const slides = document.querySelectorAll('.slide');
  let currentIndex = 0;
  setInterval(() => {
    slides[currentIndex].classList.remove('active');
    currentIndex = (currentIndex + 1) % slides.length;
    slides[currentIndex].classList.add('active');
  }, 4000);
});
