from .models import (UserProfile,
                     HashTag, City, Post, PostImage, PostVideo, Story, StoryMark, Favorite,
                     Following, Group, ChatGroup, PersonalChat, Histories)
from django.contrib import admin
class PostImagesInline(admin.TabularInline):
    model=PostImage
    extra=1
class PostVideoInline(admin.TabularInline):
    model=PostVideo
    extra=1
class PostAdmin(admin.ModelAdmin):
    inlines = [PostImagesInline,PostVideoInline]
admin.site.register(UserProfile)
admin.site.register(City)
admin.site.register(HashTag)
admin.site.register(Post,PostAdmin)
admin.site.register(Story)
admin.site.register(StoryMark)
admin.site.register(Favorite)
admin.site.register(Following)
admin.site.register(Group)
admin.site.register(ChatGroup)
admin.site.register(PersonalChat)
admin.site.register(Histories)

