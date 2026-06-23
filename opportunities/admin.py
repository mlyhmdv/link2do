from django.contrib import admin

from .models import Integration, Opportunity


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'category', 'urgency', 'deadline', 'status')
    list_filter = ('category', 'urgency', 'status')
    search_fields = ('name', 'company', 'user__email')


@admin.register(Integration)
class IntegrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'provider', 'connected')
