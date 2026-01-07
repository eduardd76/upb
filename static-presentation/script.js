// Slide navigation
let currentSlide = 0;
const totalSlides = 22;

const slides = document.querySelectorAll('.slide');
const progressBar = document.querySelector('.progress-bar');
const slideCounter = document.querySelector('.slide-counter');
const sectionLabel = document.querySelector('.section-label strong');
const navDots = document.querySelectorAll('.nav-dot');
const prevBtn = document.querySelector('.nav-btn.prev');
const nextBtn = document.querySelector('.nav-btn.next');
const sidebar = document.querySelector('.sidebar');
const sidebarOverlay = document.querySelector('.sidebar-overlay');
const menuBtn = document.querySelector('.menu-btn');
const closeBtn = document.querySelector('.close-btn');
const sidebarItems = document.querySelectorAll('.sidebar-item');

const sections = {
    0: 'Introduction',
    1: 'Introduction',
    2: 'LLM Foundations',
    3: 'LLM Foundations',
    4: 'LLM Foundations',
    5: 'LLM Foundations',
    6: 'Reasoning Models',
    7: 'Reasoning Models',
    8: 'Reasoning Models',
    9: 'Reasoning Models',
    10: 'Training',
    11: 'Training',
    12: 'Training',
    13: 'Applications',
    14: 'Applications',
    15: 'Future & Challenges',
    16: 'Future & Challenges',
    17: 'Future & Challenges',
    18: 'Practice',
    19: 'Conclusion',
    20: 'Conclusion',
    21: 'Conclusion'
};

function updateSlide() {
    // Update slides visibility
    slides.forEach((slide, index) => {
        slide.classList.remove('active');
        if (index === currentSlide) {
            slide.classList.add('active');
        }
    });

    // Update progress bar
    const progress = ((currentSlide + 1) / totalSlides) * 100;
    progressBar.style.width = progress + '%';

    // Update counter
    slideCounter.textContent = `${currentSlide + 1} / ${totalSlides}`;

    // Update section label
    sectionLabel.textContent = sections[currentSlide];

    // Update nav dots
    navDots.forEach((dot, index) => {
        dot.classList.remove('active');
        if (index === currentSlide) {
            dot.classList.add('active');
        }
    });

    // Update sidebar items
    sidebarItems.forEach((item, index) => {
        item.classList.remove('active');
        if (index === currentSlide) {
            item.classList.add('active');
        }
    });

    // Update button states
    prevBtn.disabled = currentSlide === 0;
    nextBtn.disabled = currentSlide === totalSlides - 1;
}

function goToSlide(index) {
    if (index >= 0 && index < totalSlides) {
        currentSlide = index;
        updateSlide();
    }
}

function nextSlide() {
    if (currentSlide < totalSlides - 1) {
        currentSlide++;
        updateSlide();
    }
}

function prevSlide() {
    if (currentSlide > 0) {
        currentSlide--;
        updateSlide();
    }
}

function openSidebar() {
    sidebar.classList.add('open');
    sidebarOverlay.classList.add('open');
}

function closeSidebar() {
    sidebar.classList.remove('open');
    sidebarOverlay.classList.remove('open');
}

// Event listeners
prevBtn.addEventListener('click', prevSlide);
nextBtn.addEventListener('click', nextSlide);

navDots.forEach((dot, index) => {
    dot.addEventListener('click', () => goToSlide(index));
});

menuBtn.addEventListener('click', openSidebar);
closeBtn.addEventListener('click', closeSidebar);
sidebarOverlay.addEventListener('click', closeSidebar);

sidebarItems.forEach((item, index) => {
    item.addEventListener('click', () => {
        goToSlide(index);
        closeSidebar();
    });
});

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
        e.preventDefault();
        nextSlide();
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
        e.preventDefault();
        prevSlide();
    } else if (e.key === 'Home') {
        e.preventDefault();
        goToSlide(0);
    } else if (e.key === 'End') {
        e.preventDefault();
        goToSlide(totalSlides - 1);
    } else if (e.key === 'Escape') {
        closeSidebar();
    }
});

// Touch navigation
let touchStartX = 0;
let touchEndX = 0;

document.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].screenX;
});

document.addEventListener('touchend', (e) => {
    touchEndX = e.changedTouches[0].screenX;
    const diff = touchStartX - touchEndX;
    if (Math.abs(diff) > 50) {
        if (diff > 0) {
            nextSlide();
        } else {
            prevSlide();
        }
    }
});

// Initialize
updateSlide();
