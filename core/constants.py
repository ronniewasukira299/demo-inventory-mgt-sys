# Shared constants used across the project
# Import these in your models and forms instead of hardcoding strings

USER_ROLES = [
    ('manager', 'Manager'),
    ('staff', 'Staff'),
]

MOVEMENT_TYPES = [
    ('in', 'Stock In'),
    ('out', 'Stock Out'),
    ('adjustment', 'Adjustment'),
]

PAYMENT_STATUS = [
    ('pending', 'Pending'),
    ('partial', 'Partial'),
    ('settled', 'Settled'),
]

DEBT_STATUS = [
    ('pending', 'Pending'),
    ('partially_paid', 'Partially Paid'),
    ('settled', 'Settled'),
    ('overdue', 'Overdue'),
    ('written_off', 'Written Off'),
]

INVOICE_STATUS = [
    ('draft', 'Draft'),
    ('issued', 'Issued'),
    ('partially_paid', 'Partially Paid'),
    ('paid', 'Paid'),
    ('cancelled', 'Cancelled'),
    ('overdue', 'Overdue'),
]