(() => {
  const box = document.getElementById('galleryLightbox');
  if (!box) return;
  const image = document.getElementById('lightboxImage');
  const caption = document.getElementById('lightboxCaption');
  const count = document.getElementById('lightboxCount');
  let items = [], index = 0;

  const show = () => {
    if (!items.length) return;
    const item = items[index];
    image.src = item.dataset.src;
    image.alt = item.dataset.caption || 'Exhibition stall photograph';
    caption.textContent = item.dataset.caption || '';
    count.textContent = `${index + 1} / ${items.length}`;
  };

  const open = (trigger) => {
    const galleryId = trigger.dataset.gallery;
    items = [...document.querySelectorAll(`[data-gallery="${CSS.escape(galleryId)}"]`)]
      .filter(item => item.dataset.src);
    if (!items.some(item => item === trigger)) items.unshift(trigger);
    index = items.indexOf(trigger);
    if (index < 0) index = 0;
    show();
    box.classList.add('is-open');
    box.setAttribute('aria-hidden', 'false');
    document.body.classList.add('no-scroll');
    box.querySelector('.lightbox-close').focus();
  };

  const close = () => {
    box.classList.remove('is-open');
    box.setAttribute('aria-hidden', 'true');
    image.src = '';
    document.body.classList.remove('no-scroll');
  };

  const move = step => {
    if (!items.length) return;
    index = (index + step + items.length) % items.length;
    show();
  };

  document.addEventListener('click', event => {
    const trigger = event.target.closest('.project-name-trigger, .gallery-card');
    if (trigger) open(trigger);
    if (event.target.closest('.lightbox-close')) close();
    if (event.target.closest('.lightbox-prev')) move(-1);
    if (event.target.closest('.lightbox-next')) move(1);
    if (event.target === box) close();
  });

  document.addEventListener('keydown', event => {
    if (!box.classList.contains('is-open')) return;
    if (event.key === 'Escape') close();
    if (event.key === 'ArrowLeft') move(-1);
    if (event.key === 'ArrowRight') move(1);
  });
})();
