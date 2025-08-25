from django.contrib import admin
from . models import Cat,Feeding,Toy

# Register your models here.

# to see the cat model in the admian panel
admin.site.register(Cat) 
admin.site.register(Feeding) 
admin.site.register(Toy)