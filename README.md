# Odoo 17 ERP Deployment & Custom Addon Workflows

Containerized **Odoo 17.0 + PostgreSQL 15** environment featuring the custom `enterprise_client_approval` addon (**v17.0.1.4.0**), Day 2 automated sequences, 5% UAE VAT computations, sales order gates, and functional order-to-cash workflows. Refer to your repository assets (`images/` and `Day2-Images/`) for views, forms, VAT invoices, and the QWeb PDF approval certificate.

## 1. Custom Module & Day 2 Upgrades (`enterprise_client_approval`)
* **Custom Module (`v17.0.1.4.0`):** Manages client onboarding, KYC compliance, and high-value approvals with audit trails (`mail.thread`).
* **Views & Badges:** Features color-coded tree views (`images/02-custom-module-tree-view.png`) and state workflow form views (`images/01-custom-module-form-view.png`).
* **Automated Sequences & 5% UAE VAT:** Implements `APR/YYYY/0001` sequencing and computed UAE VAT summaries (`Day2-Images/04-vat-computed-sequence-form.png`).
* **Sales Order Gate:** Enforces confirmation checks for orders exceeding `25,000.00 AED` (`Day2-Images/05-sale-order-approval-gate.png`).
* **QWeb PDF Report:** Downloadable approval certificate available at `Day2-Images/Approval_Certificate_APR_2026_0001.pdf`.

## 2. Functional Order-to-Cash & Technical Architecture
* **Order-to-Cash Workflow:** Integrates purchase receipts, inventory stock movements, sales orders, and automated 5% VAT customer invoices (`images/03-functional-vat-invoice.png`).
* **Stack & ORM:** Built with `docker-compose.yml` (`odoo:17.0` and `postgres:15`), Python ORM models (`models/client_approval.py`), yearly `ir.sequence` generation, `@api.depends` UAE VAT logic, state selection flows, and sales inheritance (`models/sale_order.py`).
* **Security & Views:** Configured with XML views, statusbar widgets, QWeb templates, and role-based ACLs separating Approval Users and Managers (`security/security.xml`).
