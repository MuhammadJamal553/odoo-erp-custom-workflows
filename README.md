# Odoo 17 ERP Deployment & Custom Addon Workflows

Containerized **Odoo 17.0 + PostgreSQL 15** ERP environment deployed via Docker Compose, featuring end-to-end functional workflows (Sales, Inventory, Purchase, 5% VAT Invoicing) and a custom Python/XML approval addon module.

## 1. Custom Module: `enterprise_client_approval`
A custom Odoo 17 application built from scratch to manage client onboarding, compliance KYC, and high-value invoice approvals with full audit trail tracking (`mail.thread`).

### Color-Coded Tree View & Status Badges
![Custom Module Tree View](images/02-custom-module-tree-view.png)

### Form View, State Workflow & Audit Chatter
![Custom Module Form View](images/01-custom-module-form-view.png)

## 2. Functional Order-to-Cash & 5% VAT Invoicing
Configured complete end-to-end ERP workflows connecting Purchase Receipts, Inventory stock movements, Sales Orders, and automated 5% VAT Customer Invoices.

![Functional VAT Invoice](images/03-functional-vat-invoice.png)

## Technical Stack & Architecture
* **Containerized Stack (`docker-compose.yml`):** Orchestrates `odoo:17.0` and `postgres:15` with persistent volumes and local `/mnt/extra-addons` hot-reloading.
* **Python ORM Model (`models/client_approval.py`):** Implements relational `Many2one` links to `res.partner`, `Selection` state transitions (`Draft` → `Pending Approval` → `Approved` / `Rejected`), and chatter field tracking.
* **XML Views (`views/client_approval_views.xml`):** Custom Tree view with row decorations (`decoration-success`, `decoration-danger`), Form view with dynamic header buttons and `statusbar` widget, and hierarchical menu actions.
* **Role-Based Security (`security/ir.model.access.csv`):** Configured Access Control Lists (ACLs) granting read, write, create, and delete permissions to internal ERP users.
