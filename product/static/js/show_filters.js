document.addEventListener('DOMContentLoaded', function () {
    const toggleBtn = document.getElementById('filter-toggle');
    const filtersPanel = document.getElementById('filters');

    if (!toggleBtn || !filtersPanel) return;

    toggleBtn.addEventListener('click', function () {
        const isOpen = filtersPanel.classList.toggle('open');

        toggleBtn.classList.toggle('active', isOpen);
        toggleBtn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });
});
