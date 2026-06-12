from django import template
import jdatetime

register = template.Library()

@register.filter
def to_jalali(date):
    """تبدیل تاریخ میلادی به شمسی"""
    if not date:
        return ''
    try:
        jalali_date = jdatetime.date.fromgregorian(date=date)
        return jalali_date.strftime('%Y/%m/%d')
    except:
        return str(date)

@register.filter
def to_jalali_full(date):
    """تبدیل تاریخ میلادی به شمسی با نام ماه"""
    if not date:
        return ''
    try:
        jalali_date = jdatetime.date.fromgregorian(date=date)
        return jalali_date.strftime('%d %B %Y')
    except:
        return str(date)
