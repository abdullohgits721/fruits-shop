from django.contrib import admin
from .models import *

# class VariantAdmin(admin.TabularInline):
#     model = name1
#     extra = 3
#     fk_name = name2
    
# class ImageAdmin(admin.TabularInline):
#     model = name1
#     extra = 3
#     fk_name = name2
    
# class ProductAdmin(admin.ModelAdmin):
#     list_display = ['title']
#     inlines = [VariantAdmin, ProductAdmin]

admin.site.register(User)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Contact)
admin.site.register(Like)
admin.site.register(Basket)
admin.site.register(Comment)