from django.contrib import admin

from contact import models

# Register your models here.


@admin.register(models.Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = ('id', 'first_name', 'last_name', 'show',
                    'phone', 'email', 'created_date', 'category')
    ordering = ('-id',)
    search_fields = ('id', 'first_name', 'last_name', 'phone', 'email')
    # list_filter = ('created_date',)
    list_per_page = 10
    list_max_show_all = 200
    list_editable = ('first_name', 'last_name', 'category','show',)
    list_display_links = ('id', 'phone', 'email', 'created_date')


@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ('id', 'name')
    ordering = ('-id',)
