from django.contrib import admin
from .models import Book,Note,Category
# Register your models here.
class BookAdmin(admin.ModelAdmin):
    list_display=('title','author','category')
    prepopulated_fields={"slug":('title',)}
    list_filter=('category',)


admin.site.register(Book,BookAdmin)
admin.site.register(Note)
admin.site.register(Category)