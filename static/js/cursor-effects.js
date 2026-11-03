(() => {
    const pointerAvailable = window.matchMedia('(hover: hover) and (pointer: fine)');
    const motionAllowed = window.matchMedia('(prefers-reduced-motion: no-preference)');
    if (!pointerAvailable.matches || !motionAllowed.matches) return;

    const cursor = document.createElement('div');
    cursor.className = 'agri-cursor';
    cursor.setAttribute('aria-hidden', 'true');
    cursor.innerHTML = '<span class="agri-cursor__ring"></span><span class="agri-cursor__dot"></span>';
    document.body.appendChild(cursor);

    const ring = cursor.querySelector('.agri-cursor__ring');
    const dot = cursor.querySelector('.agri-cursor__dot');
    const interactiveSelector = 'a, button, input, select, textarea, label, [role="button"], .feature-card, .glass-card';
    let targetX = -100;
    let targetY = -100;
    let ringX = targetX;
    let ringY = targetY;
    let frameRequested = false;

    function render() {
        ringX += (targetX - ringX) * 0.24;
        ringY += (targetY - ringY) * 0.24;
        ring.style.transform = `translate3d(${ringX}px, ${ringY}px, 0)`;
        dot.style.transform = `translate3d(${targetX}px, ${targetY}px, 0)`;
        if (Math.abs(targetX - ringX) > 0.2 || Math.abs(targetY - ringY) > 0.2) {
            frameRequested = true;
            requestAnimationFrame(render);
        } else {
            frameRequested = false;
        }
    }

    document.addEventListener('pointermove', event => {
        if (event.pointerType === 'touch') return;
        targetX = event.clientX;
        targetY = event.clientY;
        if (!frameRequested) {
            frameRequested = true;
            requestAnimationFrame(render);
        }
        cursor.classList.toggle('is-hovering', Boolean(event.target.closest(interactiveSelector)));
    }, { passive: true });

    document.addEventListener('pointerdown', event => {
        if (event.pointerType === 'touch') return;
        const ripple = document.createElement('span');
        ripple.className = 'agri-cursor__ripple';
        ripple.style.left = `${event.clientX}px`;
        ripple.style.top = `${event.clientY}px`;
        cursor.appendChild(ripple);
        ripple.addEventListener('animationend', () => ripple.remove(), { once: true });
    }, { passive: true });
})();
