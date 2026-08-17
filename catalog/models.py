from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    """A book category / genre, e.g. Fiction, Science, History."""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Book(models.Model):
    """A single book in the library catalog."""
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    category = models.ForeignKey(
        Category, related_name='books', on_delete=models.SET_NULL, null=True
    )
    price = models.DecimalField(
        max_digits=8, decimal_places=2, blank=True, null=True,
        help_text='Optional: purchase / donation price. Leave blank for reference-only items.'
    )
    published_year = models.PositiveIntegerField(blank=True, null=True)
    copies_available = models.PositiveIntegerField(default=1)
    is_featured = models.BooleanField(
        default=False, help_text='Show this book in the "Featured" section on the home page.'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} by {self.author}'

    def get_absolute_url(self):
        return reverse('catalog:book_detail', args=[self.pk])

    @property
    def in_stock(self):
        return self.copies_available > 0


class ContactMessage(models.Model):
    """Messages submitted through the public contact form."""
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.subject or "(no subject)"} - {self.name}'
