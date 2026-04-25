# Sale Approval Module — Odoo 19 Enterprise

A custom Odoo module that enforces a management approval workflow for Sales Orders exceeding $5,000.

---

## Approach

The module extends the standard `sale.order` model using Odoo's **Model Inheritance** (`_inherit`) without modifying any core code, keeping the implementation clean and upgrade-safe.

### 1. Data Models
Two custom fields were added to `sale.order`:
- `requires_management_approval` — a `Boolean` field that gets automatically checked when a high-value order is blocked.
- `approved_by_id` — a `Many2one` field linked to `res.users` to record which manager approved the order.

Both fields use `tracking=True` to automatically log any changes in the chatter.

### 2. Business Logic
The standard `action_confirm` method was overridden to intercept the confirmation flow:
- If `amount_total > 5,000` and no approval has been recorded yet, the system writes `requires_management_approval = True` and returns a warning notification instead of confirming.
- If the order has already been approved (`approved_by_id` is set), `super()` is called to proceed with the standard confirmation.

A `display_notification` action with a `next` window reload was used instead of `raise UserError` to ensure the field value is persisted correctly before the UI refreshes.

### 3. Security & Access Rights
A custom security group **Sales Approvers** was created under the Sales category. Only members of this group can see and click the Approve Order button.

### 4. UI / View Inheritance
The Sales Order form view was extended using **View Inheritance** and XPath to inject the Approve Order button into the header — without touching the original view. The button uses:
- `invisible="not requires_management_approval"` — only visible when approval is needed.
- `groups="sale_approval.group_sale_approver"` — only accessible to Sales Approvers.

### 5. Chatter Tracking
Approval actions are logged in two ways:
- `message_post()` — logs a manual notification message when the order is approved.
- `tracking=True` on both fields — automatically logs field value changes (e.g. `No → Yes` for Requires Management Approval).

---

## Module Structure

```
sale_approval/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── sale_order.py
├── security/
│   ├── groups.xml
│   └── ir.model.access.csv
├── views/
│   └── sale_order_views.xml
└── README.md
```

---

## Installation

1. Copy the `sale_approval` folder to your Odoo `addons` directory.
2. Restart the Odoo server.
3. Enable Developer Mode from **Settings → General Settings**.
4. Go to **Apps**, click **Update Apps List**.
5. Search for **Sale Approval** and click **Install**.

---

## How It Works

```
Salesperson clicks Confirm
        │
        ▼
Amount > $5,000?
   │           │
  YES          NO
   │           │
   ▼           ▼
Block +     Confirm ✅
Set flag
Show warning
        │
        ▼
Sales Approver clicks "Approve Order"
        │
        ▼
Records Approved By + Logs in Chatter
        │
        ▼
Order Confirmed ✅
```

---

## Compatibility

- **Odoo Version:** 19 Enterprise
- **Dependencies:** `sale`

---

## Author

**Abdelrahman Zakaria**
GitHub: [@Abdelrahmanzakaria](https://github.com/Abdelrahmanzakaria)