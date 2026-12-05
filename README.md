# Odoo 17 ERP Deployment & Custom Addon Workflows

Containerized **Odoo 17.0 + PostgreSQL 15** ERP environment deployed via Docker Compose, featuring end-to-end functional workflows (Sales, Inventory, Purchase, 5% VAT Invoicing) and a custom Python/XML approval addon module (`enterprise_client_approval` **v17.0.1.4.0**).

## 1. Custom Module: `enterprise_client_approval`
A custom Odoo 17 application built from scratch to manage client onboarding, compliance KYC, and high-value invoice approvals with full audit trail tracking (`mail.thread`).

### Color-Coded Tree View & Status Badges
![Custom Module Tree View](images/02-custom-module-tree-view.png)

### Form View, State Workflow & Audit Chatter
![Custom Module Form View](images/01-custom-module-form-view.png)

## 2. Day 2 Upgrades: Automated Sequences, 5% UAE VAT & Sales Order Gate (`v17.0.1.4.0`)
Extended the custom module with automated sequence numbering (`APR/YYYY/0001`), computed 5% UAE VAT financial summaries, role-based access control, Sales Order confirmation enforcement, and QWeb PDF reporting.

### Automated Sequence & 5% UAE VAT Computation (`APR/2026/0001`)
![Automated Sequence and 5% UAE VAT Form](Day2images/04-vat-computed-sequence-form.png)

### Sales Order Confirmation Gate (`> 25,000.00 AED` Validation)
![Sales Order Confirmation Validation Gate](Day2images/05-sale-order-approval-gate.png)

### Custom QWeb PDF Approval Certificate
* **Sample Generated PDF:** [Approval_Certificate_APR_2026_0001.pdf](Day2images/Approval_Certificate_APR_2026_0001.pdf)

## 3. Functional Order-to-Cash & 5% VAT Invoicing
Configured complete end-to-end ERP workflows connecting Purchase Receipts, Inventory stock movements, Sales Orders, and automated 5% VAT Customer Invoices.

![Functional VAT Invoice](images/03-functional-vat-invoice.png)

## Technical Stack & Architecture
* **Containerized Stack (`docker-compose.yml`):** Orchestrates `odoo:17.0` and `postgres:15` with persistent volumes and local `/mnt/extra-addons` hot-reloading.
* **Python ORM & Automated Sequences (`models/client_approval.py`, `data/ir_sequence_data.xml`):** Implements relational `Many2one` links to `res.partner`, yearly `ir.sequence` generation (`APR/YYYY/0001`) via `@api.model_create_multi`, computed 5% UAE VAT (`@api.depends`), `@api.constrains` positive amount validation, `Selection` state transitions (`Draft` → `Submitted` → `Approved` / `Rejected`), and chatter field tracking.
* **Core Sales Inheritance (`models/sale_order.py`, `views/sale_order_views.xml`):** Inherits `sale.order` to link approved client authorizations and overrides `action_confirm()` to block Sales Orders exceeding `25,000.00 AED` without an approved, sufficient authorization limit.
* **Custom QWeb PDF Report (`report/client_approval_report.xml`):** Binds a downloadable **Approval Certificate** to the form **Print** menu with itemized UAE VAT breakdowns and signature blocks.
* **XML Views (`views/client_approval_views.xml`):** Custom Tree view with row decorations (`decoration-success`, `decoration-danger`, `decoration-info`), Form view with dynamic header buttons and `statusbar` widget, and hierarchical menu actions.
* **Role-Based Security (`security/security.xml`, `security/ir.model.access.csv`):** Separates **Approval User** (create/submit) and **Approval Manager** (approve/reject/delete) permissions using custom `res.groups`, Access Control Lists (ACLs), and server-side `AccessError` checks.
