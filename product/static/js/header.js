const menuButton = document.querySelector('.menu-button');
const mobileNav = document.querySelector('.mobile-nav');

menuButton.addEventListener('click', () => {
    const isOpen = mobileNav.classList.toggle('open');

    menuButton.classList.toggle('open', isOpen);

    menuButton.setAttribute('aria-expanded', isOpen);

    menuButton.setAttribute('aria-label', isOpen ? 'Close menu' : 'Open menu');
});
