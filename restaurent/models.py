from django.db import models

# Create your models here.
#admin admin1234 pass
class food(models.Model):
    item=models.CharField(max_length=50)
    descrioption=models.CharField(max_length=300)
    price=models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.item
    
class order(models.Model):
    order_food=models.CharField( max_length=50)
    price=models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.order_food
