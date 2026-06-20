"""Domain configuration for Expense and Accounting Helper."""

TITLE = 'Expense and Accounting Helper'
PROBLEM = 'Small businesses lose time categorizing receipts and understanding monthly spending.'
TARGET_CUSTOMERS = 'Freelancers, shops, agencies, and local service businesses.'
FIELDS = {'expense_id': 'str', 'date': 'str', 'category': 'str', 'vendor': 'str', 'amount': 'float', 'tax': 'float'}
DERIVED_FIELDS = [{'name': 'gross_amount', 'op': 'add', 'fields': ['amount', 'tax']}]
KPI_DEFINITIONS = [{'label': 'Net expenses', 'op': 'sum', 'field': 'amount'}, {'label': 'Tax', 'op': 'sum', 'field': 'tax'}, {'label': 'Transactions', 'op': 'count'}]
ALERT_RULES = [{'field': 'amount', 'op': 'gt', 'value': 1000, 'message': 'High-value expense requires review'}]
SAMPLE_RECORDS = [{'expense_id': 'EXP-001', 'date': '2026-06-02', 'category': 'Software', 'vendor': 'Cloud Tools', 'amount': 120, 'tax': 22.8}, {'expense_id': 'EXP-002', 'date': '2026-06-04', 'category': 'Travel', 'vendor': 'Deutsche Bahn', 'amount': 89, 'tax': 6.2}]
