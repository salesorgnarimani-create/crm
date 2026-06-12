from django.shortcuts import render
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from .models import Lead, Customer, Opportunity, Project, Ticket, Invoice
import jdatetime

def dashboard(request):
    # KPIهای اصلی
    total_leads = Lead.objects.count()
    total_customers = Customer.objects.count()
    total_opportunities = Opportunity.objects.count()
    total_projects = Project.objects.count()
    open_tickets = Ticket.objects.filter(status='open').count()
    
    # محاسبات مالی
    total_sales = Invoice.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    total_received = Invoice.objects.aggregate(received=Sum('paid_amount'))['received'] or 0
    total_remaining = total_sales - total_received
    
    # آمار برای نمودارها
    leads_by_status = Lead.objects.values('status').annotate(count=Count('lead_id'))
    opportunities_by_stage = Opportunity.objects.values('stage').annotate(count=Count('opportunity_id'))
    projects_by_status = Project.objects.values('status').annotate(count=Count('project_id'))
    tickets_by_priority = Ticket.objects.values('priority').annotate(count=Count('ticket_id'))
    
    # فروش ماهانه (6 ماه اخیر) - با تاریخ شمسی
    monthly_sales = []
    today = timezone.now().date()
    
    # نام ماه‌های شمسی
    month_names = {
        1: 'فروردین', 2: 'اردیبهشت', 3: 'خرداد', 4: 'تیر',
        5: 'مرداد', 6: 'شهریور', 7: 'مهر', 8: 'آبان',
        9: 'آذر', 10: 'دی', 11: 'بهمن', 12: 'اسفند'
    }
    
    for i in range(5, -1, -1):
        month_start = today.replace(day=1) - timedelta(days=30*i)
        
        # محاسبه پایان ماه
        if month_start.month == 12:
            month_end = month_start.replace(day=31)
        else:
            next_month = month_start.replace(month=month_start.month + 1, day=1)
            month_end = next_month - timedelta(days=1)
        
        total = Invoice.objects.filter(
            invoice_date__gte=month_start,
            invoice_date__lte=month_end
        ).aggregate(total=Sum('total_amount'))['total'] or 0
        
        # تبدیل به تاریخ شمسی
        jalali_date = jdatetime.date.fromgregorian(date=month_start)
        
        monthly_sales.append({
            'month': f"{month_names[jalali_date.month]} {jalali_date.year}",
            'total': int(total)
        })
    
    context = {
        'total_leads': total_leads,
        'total_customers': total_customers,
        'total_opportunities': total_opportunities,
        'total_projects': total_projects,
        'open_tickets': open_tickets,
        'total_sales': total_sales,
        'total_received': total_received,
        'total_remaining': total_remaining,
        'leads_by_status': leads_by_status,
        'opportunities_by_stage': opportunities_by_stage,
        'projects_by_status': projects_by_status,
        'tickets_by_priority': tickets_by_priority,
        'monthly_sales': monthly_sales,
    }
    
    return render(request, 'crm_core/dashboard.html', context)