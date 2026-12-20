// M4 Perfective: Active navigation state + Back to top button
document.addEventListener('DOMContentLoaded', function () {
    // ---- Active navigation state ----
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');

    navLinks.forEach(function (link) {
        const linkPath = link.getAttribute('href');
        if (linkPath && currentPath.startsWith(linkPath) && linkPath !== '/') {
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
        } else if (linkPath === '/' && currentPath === '/') {
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
        } else {
            link.classList.remove('active');
            link.removeAttribute('aria-current');
        }
    });

    // ---- Back to top button ----
    const backToTop = document.createElement('button');
    backToTop.innerHTML = '&uarr;';
    backToTop.className = 'btn btn-accent position-fixed';
    backToTop.style.cssText = 'bottom: 1rem; right: 1rem; z-index: 1050; display: none; border-radius: 50%; width: 3.5rem; height: 3.5rem; font-size: 1.25rem;';
    backToTop.setAttribute('aria-label', 'Back to top');
    backToTop.setAttribute('id', 'back-to-top');
    document.body.appendChild(backToTop);

    window.addEventListener('scroll', function () {
        if (window.pageYOffset > 300) {
            backToTop.style.display = 'block';
        } else {
            backToTop.style.display = 'none';
        }
    });

    backToTop.addEventListener('click', function () {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
});
