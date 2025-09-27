from django.db import models
from django.contrib.auth.models import User

#Create your models here.

class Notes(models.Model):
    NOTE_CHOICES = [
        ('maths', 'Mathematics'),
        ('sci', 'Science'),
        ('eng', 'English'),
        ('Geo', 'Geology'),
        ('His',  'History'),
        ('Hin',  'Hindi')
    ]
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=200, choices=NOTE_CHOICES)
    description=models.TextField()
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name="notes"
        verbose_name_plural="notes"
 
class Homework(models.Model):
    SUBJECT_CHOICES = [
        ('maths', 'Mathematics'),
        ('sci', 'Science'),
        ('eng', 'English'),
        ('Geo', 'Geology'),
        ('His',  'History'),
        ('Hin',  'Hindi')
    ]
    TITLE_CHOICES=[
        ('chap1','chapter1'),
        ('chap2','chapter2'),
        
        ('chap5','chapter5'),
    ]
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    subject=models.CharField(max_length=50,choices=SUBJECT_CHOICES)
    title=models.CharField(max_length=100,choices= TITLE_CHOICES)
    description=models.TextField()
    due=models.DateTimeField()
    is_finished=models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
class Todo(models.Model):
    
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    is_finished=models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
    
        
    
    
    
    
