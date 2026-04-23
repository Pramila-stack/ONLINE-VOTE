from django.contrib import admin

from vote.models import Option, Poll, Vote

# Register your models here.
admin.site.register(Poll)
admin.site.register(Option)
admin.site.register(Vote)