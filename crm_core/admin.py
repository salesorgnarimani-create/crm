from django.contrib import admin
from .models import (
    Lead, Customer, Opportunity, Project, Contract,
    Task, Ticket, Asset, Invoice
)

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ['lead_code', 'organization_name', 'market_type', 'status', 'responsible_person', 'next_followup_date']
    search_fields = ['lead_code', 'organization_name', 'phone', 'email']
    list_filter = ['status', 'market_type', 'city']
    readonly_fields = ['lead_code', 'created_at', 'updated_at']

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['customer_code', 'full_name', 'market_type', 'status', 'account_manager', 'total_purchase']
    search_fields = ['customer_code', 'full_name', 'phone', 'email', 'national_id']
    list_filter = ['status', 'market_type', 'city', 'industry']
    readonly_fields = ['customer_code', 'created_at', 'updated_at', 'total_purchase']

@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ['opportunity_code', 'title', 'customer', 'service_type', 'estimated_value', 'stage', 'probability']
    search_fields = ['opportunity_code', 'title', 'customer__full_name']
    list_filter = ['stage', 'service_type', 'status']
    readonly_fields = ['opportunity_code', 'created_at', 'updated_at']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['project_code', 'name', 'customer', 'status', 'progress_percent', 'start_date']
    search_fields = ['project_code', 'name', 'customer__full_name']
    list_filter = ['status', 'service_type']
    readonly_fields = ['project_code', 'created_at', 'updated_at']

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ['contract_code', 'customer', 'contract_type', 'total_amount', 'start_date', 'end_date', 'status']
    search_fields = ['contract_code', 'customer__full_name']
    list_filter = ['contract_type', 'status']
    readonly_fields = ['contract_code', 'created_at', 'updated_at']

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'related_type', 'priority', 'responsible', 'due_date', 'status']
    search_fields = ['title', 'description']
    list_filter = ['priority', 'status', 'related_type']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['ticket_code', 'customer', 'problem_type', 'priority', 'status', 'responsible']
    search_fields = ['ticket_code', 'problem_description']
    list_filter = ['status', 'priority', 'channel']
    readonly_fields = ['ticket_code', 'created_at', 'updated_at']

@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ['asset_code', 'equipment_type', 'customer', 'brand', 'model', 'status']
    search_fields = ['asset_code', 'serial_number', 'equipment_type']
    list_filter = ['status', 'warranty_status', 'equipment_type']
    readonly_fields = ['asset_code', 'created_at', 'updated_at']

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_code', 'customer', 'total_amount', 'paid_amount', 'remaining', 'due_date', 'payment_status']
    search_fields = ['invoice_code', 'customer__full_name', 'tracking_code']
    list_filter = ['payment_status', 'payment_method']
    readonly_fields = ['invoice_code', 'created_at', 'updated_at']
