
from django.contrib import admin
from posts.models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = ("titulo", "autor", "fecha_creacion")

    list_display_links = ("titulo",)

    search_fields = ("fecha_creacion", "fecha_modificacion")

    list_filter = ("fecha_creacion", "fecha_modificacion")

    ordering = ("autor", "titulo", "fecha_creacion")

