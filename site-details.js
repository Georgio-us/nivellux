document.querySelectorAll('.nl-detail-gallery').forEach(gallery => {
    const track = gallery.querySelector('.nl-gallery-track');
    const slides = Array.from(track.children);
    const dots = Array.from(gallery.querySelectorAll('.nl-gallery-nav button'));
    const position = i => slides[i].offsetLeft;

    function update() {
        const current = slides.reduce((best, _, i) =>
            Math.abs(position(i) - track.scrollLeft) < Math.abs(position(best) - track.scrollLeft) ? i : best, 0);
        dots.forEach((dot, i) => {
            if (i === current) dot.setAttribute('aria-current', 'true');
            else dot.removeAttribute('aria-current');
        });
    }

    dots.forEach((dot, i) => {
        dot.addEventListener('click', () => track.scrollTo({
            left: position(i),
            behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
        }));
    });
    track.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
});
