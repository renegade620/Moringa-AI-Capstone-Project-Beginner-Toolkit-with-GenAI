from django.db import models

# Create your models here.
class Todo(models.Model):
    title = models.CharField(max_length=200) # short text
    description = models.TextField(blank=True) # long text, blank toggles between optional & required
    completed = models.BooleanField(default=False) # true or false
    created_at = models.DateTimeField(auto_now_add=True)  # auto sets when created
    updated_at = models.DateTimeField(auto_now=True) # auto sets when updated
    
    #Qsn:
    # what other (whatever CharField, TextField, BooleanField are) exist in Django?


    #Qsn:
    # what is the purpose of __str__ method in Django models?
    def __str__(self):
        return self.title
    
    
    #Qsn:
    # what is the purpose of Meta class in Django models?
    class Meta:
        ordering = ['-created_at'] #latest first (LIFO)