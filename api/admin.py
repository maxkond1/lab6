from django.contrib import admin
from .models import Profile, Match, Message

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'gender', 'location', 'created_at')


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('from_profile', 'to_profile', 'is_mutual', 'created_at')


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'sent_at', 'read')
