# Odoo 17 ERP Deployment & Custom Addon Workflows

Containerized **Odoo 17.0 + PostgreSQL 15** ERP environment deployed via Docker Compose, featuring end-to-end functional workflows (Sales, Inventory, Purchase, 5% VAT Invoicing) and a custom Python/XML approval addon module (`enterprise_client_approval` **v17.0.1.4.0**).

---

## 1. Custom Module: `enterprise_client_approval` (v17.0.1.4.0)
A custom Odoo 17 application built from scratch to manage client onboarding, document approvals, UAE 5% VAT computations, role-based access control, and Sales Order confirmation enforcement with full audit trail tracking (`mail.thread`).

### Day 2 Upgrades: Automated Sequence, 5% UAE VAT & Sales Order Gate (`Day2images/`)

#### Automated Sequence (`APR/2026/0001`) & 5% UAE VAT Computation
![Automated Sequence and 5% UAE VAT Form](Day2-Images/04-vat-computed-sequence-form.png)

#### Sales Order Confirmation Gate (`> 25,000.00 AED` Validation)
![Sales Order Confirmation Validation Gate](Day2-Images/05-sale-order-approval-gate (2).png)

> 📄 **Sample Generated QWeb PDF:** [View Client & Document Approval Certificate (`APR/2026/0001`)](Day2-Images/Approval_Certificate_APR_2026_0001.pdf)

---

### Day 1 Foundation: Views & State Workflow (`images/`)

#### Color-Coded Tree View & Status Badges
![Custom Module Tree View](images/02-custom-module-tree-view.png)

#### Form View, State Workflow & Audit Chatter
![Custom Module Form View](images/01-custom-module-form-view.png)

---

## 2. Functional Order-to-Cash & 5% VAT Invoicing
Configured complete end-to-end ERP workflows connecting Purchase Receipts, Inventory stock movements, Sales Orders, and automated 5% VAT Customer Invoices.

![Functional VAT Invoice](images/03-functional-vat-invoice.png)

---

## Technical Stack & Architecture
* **Containerized Stack (`docker-compose.yml`):** Orchestrates `odoo:17.0` and `postgres:15` with persistent volumes and local `/mnt/extra-addons` hot-reloading.
* **Automated Sequencing & UAE VAT Engine (`models/client_approval.py`, `data/ir_sequence_data.xml`):** Auto-generates yearly references (`APR/YYYY/0001`) via `@api.model_create_multi`, computes 5% UAE VAT (`@api.depends`) in AED, and enforces positive amount validation via `@api.constrains`.
* **Core Sales Inheritance (`models/sale_order.py`, `views/sale_order_views.xml`):** Extends `sale.order` with a filtered `Many2one` link to approved authorizations and overrides `action_confirm()` to block orders exceeding `25,000.00 AED` without sufficient approval coverage.
* **Custom QWeb PDF Report (`report/client_approval_report.xml`):** Binds a downloadable **Approval Certificate** to the form **Print** menu with itemized UAE VAT breakdowns and signature blocks.
* **Role-Based Security (`security/security.xml`, `security/ir.model.access.csv`):** Separates **Approval User** (create/submit) and **Approval Manager** (approve/reject/delete) permissions across XML button groups, ACLs, and server-side `AccessError` guards.
* **XML Views (`views/client_approval_views.xml`):** Custom Tree view with row decorations (`decoration-success`, `decoration-danger`, `decoration-info`), Form view with dynamic header buttons and `statusbar` widget, and hierarchical menu actions.
