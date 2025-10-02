from django.contrib import admin
from .models import Tag, Catorogy, Products
# Register your models here.


admin.site.register(Catorogy)
admin.site.register(Tag)
admin.site.register(Products)