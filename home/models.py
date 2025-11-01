from django.db import models

class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    content = models.TextField()
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    created_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.company}"

class ServiceHighlight(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, help_text="Font Awesome icon class")
    link = models.CharField(max_length=100)
    color = models.CharField(max_length=20, default='primary', 
                           choices=[('primary', 'Blue'), ('success', 'Green'), 
                                   ('warning', 'Yellow'), ('danger', 'Red')])
    
    def __str__(self):
        return self.title

class CompanyStat(models.Model):
    stat_number = models.CharField(max_length=20)
    stat_label = models.CharField(max_length=100)
    icon = models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.stat_number} {self.stat_label}"