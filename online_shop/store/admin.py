from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin


@admin.register(Product)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    pass


@admin.register(SubCategory)
class SubCategoryAdmin(TranslationAdmin):
    pass


@admin.register(Review)
class ReviewAdmin(TranslationAdmin):
    pass


admin.site.register(UserProfile)
admin.site.register(ProductImage)
admin.site.register(Cart)
admin.site.register(CartItem)
