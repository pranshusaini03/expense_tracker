from django.db import models

# Create your models here.
#crsf=Cross-site request forgery
#filter to check 
#call to call all data
# get to get a single row
class userDetail(models.Model):
    FullName=models.CharField(max_length=100)
    Email=models.EmailField(max_length=100,unique=True)
    Password= models.CharField(max_length=50)
    RegDate=models.DateTimeField(auto_now_add=True)

class Expense(models.Model):
    UserId=models.ForeignKey(userDetail, on_delete=models.CASCADE)
    ExpenseDate=models.DateField(null=True,blank=True)
    ExpenseItem=models.CharField(max_length=100)
    ExpenseCost=models.CharField(max_length=100)
    NoteDate=models.DateTimeField(auto_now_add=True)