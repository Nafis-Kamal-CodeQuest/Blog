from django.contrib import admin
from .models import Post
# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'post_title','post_date']
    list_display_links = ['id', 'post_title']
    

#admin.site.register(Post, PostAdmin)