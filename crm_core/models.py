from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class BaseModel(models.Model):
    """مدل پایه برای فیلدهای مشترک"""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Lead(BaseModel):
    """مدل سرنخ‌ها (برگرفته از شیت Leads)"""
    STATUS_CHOICES = [
        ("new", "جدید"),
        ("following", "در حال پیگیری"),
        ("successful_contact", "تماس موفق"),
        ("need_visit", "نیاز به بازدید"),
        ("converted", "تبدیل به فرصت"),
        ("lost", "از دست رفته"),
    ]

    MARKET_CHOICES = [
        ("b2c", "B2C"),
        ("b2b", "B2B"),
        ("b2g", "B2G"),
    ]

    lead_id = models.AutoField(primary_key=True)
    lead_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    enter_date = models.DateField(auto_now_add=True, verbose_name="تاریخ ورود")
    organization_name = models.CharField(max_length=200, verbose_name="نام/نام سازمان")
    market_type = models.CharField(max_length=20, choices=MARKET_CHOICES, blank=True, verbose_name="نوع بازار")
    phone = models.CharField(max_length=20, blank=True, verbose_name="شماره تماس")
    email = models.EmailField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    source = models.CharField(max_length=100, blank=True, verbose_name="منبع سرنخ")
    primary_need = models.TextField(blank=True, verbose_name="نیاز اولیه")
    interest_area = models.CharField(max_length=200, blank=True, verbose_name="حوزه علاقه")
    score = models.IntegerField(default=0, verbose_name="امتیاز سرنخ")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="new", verbose_name="وضعیت")
    responsible_person = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="مسئول پیگیری")
    next_followup_date = models.DateField(null=True, blank=True, verbose_name="تاریخ پیگیری بعدی")
    notes = models.TextField(blank=True, verbose_name="توضیحات")

    def save(self, *args, **kwargs):
        if not self.lead_code:
            super().save(*args, **kwargs)
            self.lead_code = f"LEAD-{self.lead_id:06d}"
            super().save(update_fields=['lead_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.lead_code} - {self.organization_name}"


class Customer(BaseModel):
    """مدل مشتریان (برگرفته از شیت Customers)"""
    MARKET_CHOICES = [
        ("b2c", "B2C"),
        ("b2b", "B2B"),
        ("b2g", "B2G"),
    ]

    STATUS_CHOICES = [
        ("active", "فعال"),
        ("inactive", "غیرفعال"),
        ("vip", "VIP"),
        ("at_risk", "در ریسک"),
    ]

    customer_id = models.AutoField(primary_key=True)
    customer_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    full_name = models.CharField(max_length=200, verbose_name="نام مشتری/سازمان")
    market_type = models.CharField(max_length=20, choices=MARKET_CHOICES, blank=True, verbose_name="نوع بازار")
    national_id = models.CharField(max_length=20, blank=True, verbose_name="شناسه ملی/کد اقتصادی")
    manager_name = models.CharField(max_length=200, blank=True, verbose_name="نام مدیر/نماینده")
    phone = models.CharField(max_length=20, blank=True)
    mobile = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    industry = models.CharField(max_length=100, blank=True, verbose_name="صنعت")
    cooperation_history = models.TextField(blank=True, verbose_name="سابقه همکاری")
    total_purchase = models.DecimalField(max_digits=15, decimal_places=0, default=0, verbose_name="میزان خرید کل")
    last_purchase_date = models.DateField(null=True, blank=True, verbose_name="آخرین خرید")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active", verbose_name="وضعیت مشتری")
    account_manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="مسئول حساب")
    notes = models.TextField(blank=True, verbose_name="یادداشت‌ها")

    def save(self, *args, **kwargs):
        if not self.customer_code:
            super().save(*args, **kwargs)
            self.customer_code = f"CUST-{self.customer_id:06d}"
            super().save(update_fields=['customer_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer_code} - {self.full_name}"


class Opportunity(BaseModel):
    """مدل فرصت‌های فروش (برگرفته از شیت Opportunities)"""
    STAGE_CHOICES = [
        ("identify_need", "شناسایی نیاز"),
        ("visit", "بازدید"),
        ("design", "طراحی"),
        ("proforma", "پیش‌فاکتور"),
        ("negotiation", "مذاکره"),
        ("contract", "قرارداد"),
        ("execution", "اجرا"),
        ("delivery", "تحویل"),
        ("settlement", "تسویه"),
    ]

    SERVICE_CHOICES = [
        ("cable_network", "شبکه کابلی"),
        ("wireless", "وایرلس"),
        ("cctv", "دوربین مداربسته"),
        ("security_system", "سیستم امنیتی"),
        ("support", "پشتیبانی و نگهداری"),
    ]

    opportunity_id = models.AutoField(primary_key=True)
    opportunity_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="مشتری")
    title = models.CharField(max_length=200, verbose_name="عنوان فرصت")
    service_type = models.CharField(max_length=30, choices=SERVICE_CHOICES, verbose_name="نوع خدمت")
    estimated_value = models.DecimalField(max_digits=15, decimal_places=0, default=0, verbose_name="ارزش تخمینی")
    probability = models.IntegerField(default=0, help_text="درصد", verbose_name="احتمال موفقیت")
    stage = models.CharField(max_length=30, choices=STAGE_CHOICES, default="identify_need", verbose_name="مرحله فروش")
    created_date = models.DateField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    expected_close_date = models.DateField(null=True, blank=True, verbose_name="تاریخ پیش‌بینی بستن")
    competitor = models.CharField(max_length=200, blank=True, verbose_name="رقیب")
    win_loss_reason = models.TextField(blank=True, verbose_name="دلیل برد/باخت")
    sales_responsible = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="مسئول فروش")
    status = models.CharField(max_length=20, choices=[("open", "باز"), ("won", "برده"), ("lost", "باخته")], default="open")

    def save(self, *args, **kwargs):
        if not self.opportunity_code:
            super().save(*args, **kwargs)
            self.opportunity_code = f"OPP-{self.opportunity_id:06d}"
            super().save(update_fields=['opportunity_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.opportunity_code} - {self.title}"


class Project(BaseModel):
    """مدل پروژه‌ها (برگرفته از شیت Projects)"""
    STATUS_CHOICES = [
        ("planning", "برنامه‌ریزی"),
        ("execution", "اجرا"),
        ("testing", "تست"),
        ("delivery", "تحویل"),
        ("warranty", "گارانتی"),
        ("closed", "بسته شده"),
        ("stopped", "متوقف شده"),
    ]

    project_id = models.AutoField(primary_key=True)
    project_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    opportunity = models.ForeignKey(Opportunity, on_delete=models.CASCADE, verbose_name="فرصت مرتبط")
    name = models.CharField(max_length=200, verbose_name="نام پروژه")
    service_type = models.CharField(max_length=30, choices=Opportunity.SERVICE_CHOICES, verbose_name="نوع خدمت")
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="مشتری")
    start_date = models.DateField(verbose_name="تاریخ شروع")
    planned_end_date = models.DateField(verbose_name="تاریخ پایان برنامه‌ریزی شده")
    actual_end_date = models.DateField(null=True, blank=True, verbose_name="تاریخ پایان واقعی")
    project_manager = models.CharField(max_length=100, blank=True, verbose_name="مدیر پروژه")
    execution_team = models.TextField(blank=True, verbose_name="تیم اجرا")
    budget = models.DecimalField(max_digits=15, decimal_places=0, default=0, verbose_name="بودجه")
    actual_cost = models.DecimalField(max_digits=15, decimal_places=0, default=0, verbose_name="هزینه واقعی")
    progress_percent = models.IntegerField(default=0, verbose_name="درصد پیشرفت")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="planning", verbose_name="وضعیت")
    risks = models.TextField(blank=True, verbose_name="ریسک‌ها")
    description = models.TextField(blank=True, verbose_name="توضیحات")

    @property
    def profit(self):
        return self.budget - self.actual_cost

    def save(self, *args, **kwargs):
        if not self.project_code:
            super().save(*args, **kwargs)
            self.project_code = f"PRJ-{self.project_id:06d}"
            super().save(update_fields=['project_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.project_code} - {self.name}"


class Contract(BaseModel):
    """مدل قراردادها (برگرفته از شیت Contracts)"""
    CONTRACT_TYPE_CHOICES = [
        ("fixed", "قیمت ثابت"),
        ("time_material", "زمان و مواد"),
        ("maintenance", "نگهداری"),
    ]

    PAYMENT_CONDITIONS = [
        ("prepaid", "پیش‌پرداخت"),
        ("installment", "اقساطی"),
        ("postpaid", "پس‌پرداخت"),
    ]

    contract_id = models.AutoField(primary_key=True)
    contract_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="مشتری")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name="پروژه مرتبط")
    contract_type = models.CharField(max_length=30, choices=CONTRACT_TYPE_CHOICES, verbose_name="نوع قرارداد")
    start_date = models.DateField(verbose_name="تاریخ شروع")
    end_date = models.DateField(verbose_name="تاریخ پایان")
    total_amount = models.DecimalField(max_digits=15, decimal_places=0, verbose_name="مبلغ قرارداد")
    payment_conditions = models.CharField(max_length=30, choices=PAYMENT_CONDITIONS, verbose_name="شرایط پرداخت")
    status = models.CharField(max_length=20, choices=[("active", "فعال"), ("expired", "منقضی"), ("cancelled", "لغو شده")], default="active")
    contract_file = models.FileField(upload_to='contracts/', blank=True, null=True, verbose_name="فایل قرارداد")
    will_renew = models.BooleanField(default=False, verbose_name="تمدید می‌شود؟")
    renewal_reminder_date = models.DateField(null=True, blank=True, verbose_name="تاریخ یادآوری تمدید")

    def save(self, *args, **kwargs):
        if not self.contract_code:
            super().save(*args, **kwargs)
            self.contract_code = f"CTR-{self.contract_id:06d}"
            super().save(update_fields=['contract_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.contract_code} - {self.customer.full_name}"


class Task(BaseModel):
    """مدل وظایف (برگرفته از شیت Tasks)"""
    PRIORITY_CHOICES = [
        ("critical", "بحرانی"),
        ("high", "بالا"),
        ("medium", "متوسط"),
        ("low", "پایین"),
    ]

    STATUS_CHOICES = [
        ("open", "باز"),
        ("in_progress", "در حال انجام"),
        ("done", "انجام شد"),
        ("cancelled", "لغو شد"),
    ]

    RELATED_TYPES = [
        ("lead", "سرنخ"),
        ("customer", "مشتری"),
        ("opportunity", "فرصت"),
        ("project", "پروژه"),
        ("ticket", "تیکت"),
    ]

    task_id = models.AutoField(primary_key=True)
    related_type = models.CharField(max_length=20, choices=RELATED_TYPES, verbose_name="مرتبط با")
    related_id = models.IntegerField(verbose_name="شناسه مرتبط")
    title = models.CharField(max_length=200, verbose_name="عنوان کار")
    description = models.TextField(blank=True, verbose_name="شرح")
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default="medium")
    responsible = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="مسئول")
    created_date = models.DateField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    due_date = models.DateField(verbose_name="موعد انجام")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="open")
    completion_date = models.DateField(null=True, blank=True, verbose_name="تاریخ انجام")
    result = models.TextField(blank=True, verbose_name="نتیجه")
    notes = models.TextField(blank=True, verbose_name="یادداشت")

    def __str__(self):
        return f"{self.title} - {self.get_status_display()}"


class Ticket(BaseModel):
    """مدل تیکت‌های پشتیبانی (برگرفته از شیت Tickets)"""
    PRIORITY_CHOICES = [
        ("critical", "بحرانی"),
        ("high", "بالا"),
        ("medium", "متوسط"),
        ("low", "پایین"),
    ]

    STATUS_CHOICES = [
        ("open", "باز"),
        ("in_review", "در حال بررسی"),
        ("waiting_customer", "منتظر مشتری"),
        ("resolved", "حل شده"),
        ("closed", "بسته شده"),
    ]

    CHANNEL_CHOICES = [
        ("phone", "تلفن"),
        ("email", "ایمیل"),
        ("chat", "چت"),
        ("in_person", "حضوری"),
    ]

    ticket_id = models.AutoField(primary_key=True)
    ticket_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="مشتری")
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="پروژه مرتبط")
    register_date = models.DateField(auto_now_add=True, verbose_name="تاریخ ثبت")
    problem_type = models.CharField(max_length=100, verbose_name="نوع مشکل")
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default="medium")
    channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES, verbose_name="کانال دریافت")
    problem_description = models.TextField(verbose_name="شرح مشکل")
    sla = models.CharField(max_length=100, blank=True, verbose_name="SLA")
    responsible = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="مسئول رسیدگی")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="open")
    resolution_date = models.DateField(null=True, blank=True, verbose_name="تاریخ حل")
    response_time = models.DurationField(null=True, blank=True, verbose_name="مدت زمان پاسخ")
    satisfaction_score = models.IntegerField(null=True, blank=True, choices=[(1,1),(2,2),(3,3),(4,4),(5,5)], verbose_name="امتیاز رضایت")

    def save(self, *args, **kwargs):
        if not self.ticket_code:
            super().save(*args, **kwargs)
            self.ticket_code = f"TKT-{self.ticket_id:06d}"
            super().save(update_fields=['ticket_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.ticket_code} - {self.problem_type}"


class Asset(BaseModel):
    """مدل تجهیزات (برگرفته از شیت Assets)"""
    WARRANTY_STATUS = [
        ("in_warranty", "در گارانتی"),
        ("expired", "منقضی شده"),
        ("no_warranty", "بدون گارانتی"),
    ]

    STATUS_CHOICES = [
        ("active", "فعال"),
        ("maintenance", "در تعمیر"),
        ("broken", "خراب"),
        ("retired", "بازنشسته"),
    ]

    asset_id = models.AutoField(primary_key=True)
    asset_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="مشتری")
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="پروژه مرتبط")
    equipment_type = models.CharField(max_length=100, verbose_name="نوع تجهیز")
    brand = models.CharField(max_length=100, blank=True, verbose_name="برند")
    model = models.CharField(max_length=100, blank=True, verbose_name="مدل")
    serial_number = models.CharField(max_length=100, blank=True, verbose_name="سریال")
    installation_location = models.CharField(max_length=200, blank=True, verbose_name="محل نصب")
    installation_date = models.DateField(null=True, blank=True, verbose_name="تاریخ نصب")
    warranty_status = models.CharField(max_length=30, choices=WARRANTY_STATUS, default="no_warranty", verbose_name="وضعیت گارانتی")
    warranty_end_date = models.DateField(null=True, blank=True, verbose_name="تاریخ پایان گارانتی")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="active", verbose_name="وضعیت فعلی")
    notes = models.TextField(blank=True, verbose_name="توضیحات")

    def save(self, *args, **kwargs):
        if not self.asset_code:
            super().save(*args, **kwargs)
            self.asset_code = f"AST-{self.asset_id:06d}"
            super().save(update_fields=['asset_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.asset_code} - {self.equipment_type}"


class Invoice(BaseModel):
    """مدل فاکتورها (برگرفته از شیت Invoices)"""
    PAYMENT_STATUS = [
        ("paid", "پرداخت شده"),
        ("partial", "بخشی پرداخت شده"),
        ("unpaid", "معوق"),
    ]

    PAYMENT_METHOD = [
        ("cash", "نقدی"),
        ("check", "چک"),
        ("card", "کارت خوان"),
        ("transfer", "انتقال بانکی"),
    ]

    invoice_id = models.AutoField(primary_key=True)
    invoice_code = models.CharField(max_length=20, unique=True, blank=True, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="مشتری")
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="پروژه مرتبط")
    invoice_date = models.DateField(verbose_name="تاریخ فاکتور")
    total_amount = models.DecimalField(max_digits=15, decimal_places=0, verbose_name="مبلغ کل")
    paid_amount = models.DecimalField(max_digits=15, decimal_places=0, default=0, verbose_name="مبلغ دریافتی")
    due_date = models.DateField(verbose_name="تاریخ سررسید")
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default="unpaid", verbose_name="وضعیت پرداخت")
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD, blank=True, verbose_name="روش پرداخت")
    tracking_code = models.CharField(max_length=100, blank=True, verbose_name="شماره پیگیری")
    notes = models.TextField(blank=True, verbose_name="توضیحات")

    @property
    def remaining(self):
        return self.total_amount - self.paid_amount

    def save(self, *args, **kwargs):
        if not self.invoice_code:
            super().save(*args, **kwargs)
            self.invoice_code = f"INV-{self.invoice_id:06d}"
            super().save(update_fields=['invoice_code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.invoice_code} - {self.customer.full_name} - {self.total_amount:,} تومان"
