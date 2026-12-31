
document.addEventListener("DOMContentLoaded", function () {

    const box = document.getElementById("galleryLightbox");

    if (!box) return;

    const image = document.getElementById("lightboxImage");
    const caption = document.getElementById("lightboxCaption");
    const count = document.getElementById("lightboxCount");

    let items = [];
    let index = 0;

    function showPhoto() {
        if (!items.length) return;

        const item = items[index];

        image.src = item.dataset.src;
        image.alt = item.dataset.caption || "Exhibition Stall";
        caption.textContent = item.dataset.caption || "";
        count.textContent = (index + 1) + " / " + items.length;
    }

    function openGallery(trigger) {

        const galleryId = trigger.dataset.gallery;

        items = Array.from(
            document.querySelectorAll(".portfolio-project-trigger, .gallery-card")
        ).filter(function (item) {
            return item.dataset.gallery === galleryId && item.dataset.src;
        });

        index = items.indexOf(trigger);

        if (index === -1) return;

        showPhoto();

        box.classList.add("is-open");
        box.setAttribute("aria-hidden", "false");
        document.body.classList.add("no-scroll");
    }

    function closeGallery() {
        box.classList.remove("is-open");
        box.setAttribute("aria-hidden", "true");
        image.src = "";
        document.body.classList.remove("no-scroll");
    }

    function changePhoto(step) {
        if (!items.length) return;

        index = (index + step + items.length) % items.length;
        showPhoto();
    }

    document.addEventListener("click", function (event) {

        const trigger = event.target.closest(
            ".portfolio-project-trigger, .gallery-card"
        );

        if (trigger) {
            openGallery(trigger);
            return;
        }

        if (event.target.closest(".lightbox-close")) {
            closeGallery();
        }

        if (event.target.closest(".lightbox-prev")) {
            changePhoto(-1);
        }

        if (event.target.closest(".lightbox-next")) {
            changePhoto(1);
        }

        if (event.target === box) {
            closeGallery();
        }
    });

    document.addEventListener("keydown", function (event) {

        if (!box.classList.contains("is-open")) return;

        if (event.key === "Escape") closeGallery();
        if (event.key === "ArrowLeft") changePhoto(-1);
        if (event.key === "ArrowRight") changePhoto(1);

    });

});