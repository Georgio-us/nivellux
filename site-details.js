document.querySelectorAll('.nl-detail-gallery').forEach(gallery => {
    const track = gallery.querySelector('.nl-gallery-track');
    const slides = Array.from(track.children);
    const dots = Array.from(gallery.querySelectorAll('.nl-gallery-nav button'));
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const position = i => slides[i].offsetLeft;

    const activeSlide = () => slides.reduce((best, _, i) =>
        Math.abs(position(i) - track.scrollLeft) < Math.abs(position(best) - track.scrollLeft) ? i : best, 0);

    function update() {
        const current = activeSlide();
        dots.forEach((dot, i) => {
            if (i === current) dot.setAttribute('aria-current', 'true');
            else dot.removeAttribute('aria-current');
        });
    }

    function goTo(index) {
        const target = Math.max(0, Math.min(slides.length - 1, index));
        track.scrollTo({ left: position(target), behavior: motion.matches ? 'instant' : 'smooth' });
    }

    dots.forEach((dot, i) => dot.addEventListener('click', () => goTo(i)));
    track.addEventListener('keydown', event => {
        if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
        event.preventDefault();
        goTo(activeSlide() + (event.key === 'ArrowRight' ? 1 : -1));
    });
    track.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
});
