document.addEventListener('DOMContentLoaded', () => {
    const courseSearch = document.getElementById('courseSearch');
    const semesterFilter = document.getElementById('semesterFilter');
    const categoryFilter = document.getElementById('categoryFilter');
    const courseCards = document.querySelectorAll('.course-card');

    function filterCourses() {
        const searchTerm = courseSearch.value.toLowerCase();
        const semester = semesterFilter.value;
        const category = categoryFilter.value;

        courseCards.forEach(card => {
            const title = card.querySelector('h3').textContent.toLowerCase();
            const cardSemester = card.dataset.semester;
            const cardCategory = card.dataset.category;

            const matchesSearch = title.includes(searchTerm);
            const matchesSemester = semester === '' || cardSemester === semester;
            const matchesCategory = category === '' || cardCategory === category;

            if (matchesSearch && matchesSemester && matchesCategory) {
                card.style.display = 'flex';
            } else {
                card.style.display = 'none';
            }
        });
    }

    courseSearch.addEventListener('input', filterCourses);
    semesterFilter.addEventListener('change', filterCourses);
    categoryFilter.addEventListener('change', filterCourses);

    // Theme toggle functionality
    const themeToggle = document.getElementById('themeToggle');
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark-theme');
        const icon = themeToggle.querySelector('i');
        icon.classList.toggle('fa-moon');
        icon.classList.toggle('fa-sun');
    });
});