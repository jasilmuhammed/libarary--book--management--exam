from django.db import models

# Create your models here.

class Bookmodel(models.Model):
    title = models.CharField(max_length=50)
    author = models.CharField(max_length=50)
    category = models.CharField(max_length=50)
    isbn = models.CharField(max_length=50)
    available_copies = models.IntegerField()

class bookrecord(models.Model):
    book = models.ForeignKey(Bookmodel, on_delete=models.CASCADE)
    borrower_name = models.CharField(max_length=50)
    borrower_email = models.EmailField()
    borrow_date = models.DateField(auto_now_add=True)
    is_returned = models.BooleanField(default=False)

def __str__(self):
    return self.name