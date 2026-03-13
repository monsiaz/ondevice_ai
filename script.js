// Mobile nav toggle
const toggle = document.querySelector('.nav-toggle');
const links = document.querySelector('.nav-links');
if (toggle && links) {
    toggle.addEventListener('click', () => {
        const isOpen = links.classList.toggle('active');
        toggle.setAttribute('aria-expanded', isOpen);
    });
}

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
        const target = document.querySelector(a.getAttribute('href'));
        if (target) {
            e.preventDefault();
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            if (links) links.classList.remove('active');
        }
    });
});

// Nav background on scroll
const nav = document.querySelector('.nav');
if (nav) {
    let ticking = false;
    window.addEventListener('scroll', () => {
        if (!ticking) {
            requestAnimationFrame(() => {
                nav.style.boxShadow = window.scrollY > 20
                    ? '0 1px 12px rgba(0,0,0,0.08)'
                    : 'none';
                ticking = false;
            });
            ticking = true;
        }
    }, { passive: true });
}
