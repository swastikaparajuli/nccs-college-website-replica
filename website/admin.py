from django.contrib import admin
from .models import CarouselImage, ContactMessage, GalleryImage, AcademicProgram

@admin.register(CarouselImage) #Registers our model in Django Admin.
class CarouselImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'image', 'is_active', 'order') #Shows these fields in the admin list.
    list_editable = ('is_active', 'order')
    list_filter = ('is_active',)
    search_fields = ('title',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'created_at')
    list_editable = ('is_active',)
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at',)

@admin.register(AcademicProgram)
class AcademicProgramAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_name', 'duration', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    list_filter = ('is_active',)
    search_fields = ('name', 'short_name')
    prepopulated_fields = {'slug':('short_name',)}