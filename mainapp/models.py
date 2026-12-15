from django.db import models

class Enquiry(models.Model):
    name = models.CharField(max_length=120)
    company = models.CharField(max_length=150, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    event_name = models.CharField(max_length=160, blank=True)
    stall_size = models.CharField(max_length=80, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_contacted = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Enquiries"

    def __str__(self):
        return f"{self.name} — {self.created_at:%d %b %Y}"

class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    subtitle = models.CharField(max_length=220, blank=True)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to="portfolio/covers/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "-created_at"]

    def __str__(self):
        return self.title

class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name="photos", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="portfolio/gallery/")
    caption = models.CharField(max_length=180, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.project.title} photo {self.pk or ''}"
