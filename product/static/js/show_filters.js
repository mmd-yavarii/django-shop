const filterToggle = document.getElementById('filter-toggle');
const filters = document.getElementById('filters');

filterToggle.addEventListener('click', () => {
    const isOpen = filters.classList.toggle('open');

    filterToggle.classList.toggle('active', isOpen);

    filterToggle.setAttribute('aria-expanded', isOpen);
});
