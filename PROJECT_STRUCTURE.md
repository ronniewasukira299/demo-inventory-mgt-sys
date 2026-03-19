# Project Structure — Supplier, Inventory, Invoicing & Debt Management System

## Directory Tree
```
inventory-mgt-system/
│
├── accounts/                           # User authentication & management
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py                        # CustomUserAdmin
│   ├── apps.py
│   ├── decorators.py                   # manager_required decorator
│   ├── forms.py                        # Login, registration, password reset
│   ├── models.py                       # Custom User (role: manager / staff)
│   ├── tests.py
│   ├── urls.py
│   └── views.py                        # Login, logout, register, profile
│
├── core/                               # Suppliers, Products, Stock
│   ├── management/commands/
│   │   └── seed_data.py                # Sample data loader
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py                        # SupplierAdmin, ProductAdmin, StockMovementAdmin
│   ├── apps.py
│   ├── context_processors.py           # site_nav — low stock count, user role
│   ├── forms.py                        # SupplierForm, ProductForm, StockMovementForm
│   ├── models.py                       # Supplier, Product, StockMovement
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── customers/                          # Customers & Debt — owned by Anitah
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                        # CustomerForm, DebtForm
│   ├── models.py                       # Customer, Debt
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── invoicing/                          # Invoices, Receipts — owned by Okedi
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                        # InvoiceForm, ReceiptForm
│   ├── models.py                       # Invoice, InvoiceItem, Receipt
│   ├── signals.py                      # Receipt post_save → updates Debt
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── dashboard/                          # Manager dashboard — built by Ronnie Week 9
│   ├── __init__.py
│   ├── apps.py
│   ├── urls.py
│   └── views.py                        # No models — reads from all apps
│
├── api/                                # JSON endpoints for AJAX
│   ├── migrations/
│   ├── __init__.py
│   ├── apps.py
│   ├── urls.py
│   └── views.py                        # Product list, Supplier list endpoints
│
├── inventory_mgt/                      # Project settings & config
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py                         # Root URL routing
│   └── wsgi.py
│
├── templates/                          # All HTML templates (Nsimbi — delivered Week 5)
│   ├── base.html
│   ├── accounts/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── password_reset.html
│   │   └── profile.html
│   ├── core/
│   │   ├── landing.html
│   │   ├── supplier_list.html
│   │   ├── supplier_detail.html
│   │   ├── supplier_form.html
│   │   ├── product_list.html
│   │   ├── product_detail.html
│   │   ├── product_form.html
│   │   ├── stock_movement_form.html
│   │   └── contact.html
│   ├── customers/
│   │   ├── customer_list.html
│   │   ├── customer_detail.html
│   │   ├── customer_form.html
│   │   ├── debt_list.html
│   │   ├── debt_detail.html
│   │   └── debt_form.html
│   ├── invoicing/
│   │   ├── invoice_list.html
│   │   ├── invoice_detail.html
│   │   ├── invoice_create.html
│   │   └── receipt_create.html
│   └── dashboard/
│       └── manager_dashboard.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── .env.example
├── .gitignore
├── db.sqlite3
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
├── MODELS_REFERENCE.md
├── API_DOCUMENTATION.md
├── DATABASE_SCHEMA.md
├── ARCHITECTURE_DECISIONS.md
├── PROJECT_STRUCTURE.md
└── CONTRIBUTING.md
```

---

## App Ownership

| App | Owner | Models |
|-----|-------|--------|
| accounts | Rwot | User (role: manager/staff) |
| core | Rwot | Supplier, Product, StockMovement |
| api | Rwot | No models — JSON endpoints |
| customers | Anitah | Customer, Debt |
| invoicing | Okedi | Invoice, InvoiceItem, Receipt |
| dashboard | Ronnie | No models — reads from all apps |

---

## Model Relationships
```
Supplier ──(1:N)──► Product
Product ──(1:N)──► StockMovement
Product ──(1:N)──► InvoiceItem

Customer ──(1:N)──► Debt
Customer ──(1:N)──► Invoice

Invoice ──(1:N)──► InvoiceItem
Invoice ──(1:N)──► Receipt

Receipt ──(post_save signal)──► updates Debt.amount_paid
```

---

## Cross-App Import Rules

- invoicing imports Customer from customers.models
- invoicing imports Product from core.models
- dashboard imports from core, customers, invoicing
- Nobody imports from invoicing or dashboard
- Never duplicate a model — import it instead

---

## URL Routing
```
/admin/           → Django admin
/accounts/        → accounts.urls
/                 → core.urls (landing, suppliers, products)
/customers/       → customers.urls
/invoices/        → invoicing.urls
/dashboard/       → dashboard.urls
/api/             → api.urls
```

---

## User Roles

| Role | Access |
|------|--------|
| manager | Full access — create, edit, delete, dashboard |
| staff | Read and create invoices — no dashboard, no delete |

---

## Branching Strategy

| Branch | Purpose |
|--------|---------|
| main | Production only — never push directly |
| dev | Integration — PR required |
| feature/rwot-* | Rwot's feature work |
| feature/anitah-* | Anitah's feature work |
| feature/okedi-* | Okedi's feature work |

---

## Development Workflow

1. Pull latest dev
2. Work on your feature branch
3. Write tests as you go
4. Push feature branch
5. Open PR to dev
6. Ronnie reviews and merges

---

## Deployment

- Development: `python manage.py runserver` with SQLite
- Production: Gunicorn + Nginx + PostgreSQL + Docker
- CI: GitHub Actions runs tests on every push to dev