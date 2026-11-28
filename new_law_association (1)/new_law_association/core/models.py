from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Lawyer(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    designation = models.CharField(max_length=120, help_text="e.g. Senior Partner")
    specialization = models.CharField(max_length=200)
    photo = models.ImageField(upload_to="lawyers/")
    experience_years = models.PositiveIntegerField(default=0)
    bar_enrollment = models.CharField("Bar enrollment no.", max_length=80, blank=True)
    languages = models.CharField(max_length=120, blank=True, help_text="Comma separated")
    short_bio = models.CharField(max_length=220)
    bio = models.TextField()
    education = models.TextField(blank=True, help_text="One entry per line")
    notable_cases = models.TextField(blank=True, help_text="One case per line")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("lawyer_detail", args=[self.slug])

    def education_list(self):
        return [l.strip() for l in self.education.splitlines() if l.strip()]

    def cases_list(self):
        return [l.strip() for l in self.notable_cases.splitlines() if l.strip()]

    def language_list(self):
        return [l.strip() for l in self.languages.split(",") if l.strip()]

    def __str__(self):
        return self.name


class PracticeArea(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    client_name = models.CharField(max_length=100)
    matter = models.CharField(max_length=100, blank=True)
    text = models.TextField()
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.client_name


class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    lawyer = models.ForeignKey(Lawyer, null=True, blank=True, on_delete=models.SET_NULL)
    practice_area = models.ForeignKey(PracticeArea, null=True, blank=True, on_delete=models.SET_NULL)
    preferred_date = models.DateField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} – {self.preferred_date}"
