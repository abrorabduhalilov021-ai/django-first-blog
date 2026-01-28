from django.contrib import admin
from . import models

# Register your models here.

@admin.register(models.PostReport)
class PostReportAdmin(admin.ModelAdmin):
    pass


@admin.register(models.HomeSlider)
class HomeSliderAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'created_at']
    list_display_links = ['id', 'title']
    list_filter = ['created_at']


@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}

class PostPhotoInline(admin.TabularInline):
    model = models.PostPhoto
    extra = 4


class CommentInline(admin.StackedInline):
    model = models.Comment
    extra = 1

@admin.register(models.Post)
class PostAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    inlines = [PostPhotoInline, CommentInline]



# admin.site.register(models.HomeSlider)
# admin.site.register(models.Category)
# admin.site.register(models.Post)
# admin.site.register(models.Comment)
