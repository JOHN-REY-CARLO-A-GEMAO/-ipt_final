document.addEventListener('DOMContentLoaded', () => {
    // --- Loading Screen ---
    const loadingScreen = document.getElementById('loading-screen');
    window.addEventListener('load', () => {
        // Fade out the loading screen
        loadingScreen.style.opacity = '0';
        // Remove it from the DOM after the transition
        setTimeout(() => {
            loadingScreen.style.display = 'none';
        }, 500);
    });

    // --- Custom Cursor ---
    const cursor = document.getElementById('cursor');
    document.addEventListener('mousemove', e => {
        cursor.style.left = e.clientX + 'px';
        cursor.style.top = e.clientY + 'px';
    });

    // --- Scroll Progress Bar ---
    const progressBar = document.getElementById('scroll-progress-bar');
    window.addEventListener('scroll', () => {
        const scrollTop = document.documentElement.scrollTop;
        const scrollHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrollPercent = (scrollTop / scrollHeight) * 100;
        progressBar.style.width = scrollPercent + '%';
    });

    // --- Scroll Animations ("Chakra Flow") ---
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, {
        threshold: 0.1
    });

    const gameCards = document.querySelectorAll('.game-card');
    gameCards.forEach(card => {
        observer.observe(card);
    });

    // --- Theme Toggle --- (Moved to the next step's logic, but listener is here)
    const themeToggle = document.getElementById('theme-toggle');
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('day-mode');
        // Update button text
        if (document.body.classList.contains('day-mode')) {
            themeToggle.textContent = 'Night Mode';
        } else {
            themeToggle.textContent = 'Day Mode';
        }
    });
});
