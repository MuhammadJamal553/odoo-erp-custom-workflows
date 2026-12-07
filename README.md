# 🏢 Odoo 17 ERP Deployment & Custom Workflow Automation

### Containerized ERP Environment | Custom Python/XML Addon | UAE 5% VAT | Business Process Automation

[![Odoo](https://img.shields.io/badge/Odoo-17.0-714B67?logo=odoo)](https://www.odoo.com/)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?logo=postgresql)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker)](https://www.docker.com/)
[![ERP](https://img.shields.io/badge/ERP-Custom%20Workflows-success)](https://github.com/MuhammadJamal553/odoo-erp-custom-workflows)

An end-to-end **Odoo 17 Enterprise Resource Planning (ERP) implementation** deployed using Docker Compose, featuring integrated Sales, Purchase, Inventory, and Customer Invoicing workflows, alongside a custom Python/XML addon for client onboarding, document approvals, UAE 5% VAT calculations, and controlled Sales Order confirmation.

This repository documents a three-day development journey involving ERP deployment, custom module development, business process automation, financial validation, and implementation evidence.

The project demonstrates practical experience with Odoo customization, Python development, XML-based interface design, PostgreSQL, Docker, and ERP business workflows.

---

# 📌 Project Overview

| Component | Implementation |
|---|---|
| ERP Platform | Odoo 17.0 |
| Database | PostgreSQL 15 |
| Deployment | Docker Compose |
| Backend Development | Python |
| Frontend Customization | XML Views |
| Reporting | QWeb PDF Reports |
| Business Logic | Odoo ORM, Computed Fields, Constraints |
| Security | Groups, ACLs, Access Control |
| Tax Configuration | UAE 5% VAT |
| Currency | AED |
| Custom Addon | `enterprise_client_approval` |
| Addon Version | `17.0.1.4.0` |
| Development Documentation | 3 Days |

## 🎯 Project Objectives

- Deploy a containerized Odoo 17 ERP environment.
- Configure PostgreSQL as the persistent database backend.
- Implement functional Purchase, Inventory, Sales, and Invoicing workflows.
- Develop a custom Odoo addon using Python and XML.
- Implement client onboarding and document approval workflows.
- Automate approval reference generation.
- Calculate UAE 5% VAT in AED.
- Enforce approval requirements before confirming qualifying Sales Orders.
- Implement role-based permissions for approval users and managers.
- Generate downloadable PDF approval certificates.
- Maintain business activity and approval history through Odoo chatter.
- Document implementation progress with screenshots and technical evidence.

---

# 🚀 Three-Day Development Journey

## Day 1 — Odoo Deployment & Custom Approval Module Foundation

**Focus:** Custom module development, interface customization, and approval workflow foundation.

The first development stage established the foundation of the custom `enterprise_client_approval` addon.

### Implemented Features

**1. Custom Module Interface**
- Developed custom Odoo tree and form views.
- Added hierarchical menu actions.
- Implemented status badges.
- Used color-coded row decorations to distinguish approval states.

**2. Approval State Workflow**
- Created a structured approval workflow.
- Implemented dynamic form header buttons.
- Added a statusbar widget.
- Integrated Odoo chatter for activity and audit history.

**3. Audit Trail**
- Used Odoo's `mail.thread` functionality.
- Enabled tracking of relevant record changes.
- Improved visibility into approval activities.

### Day 1 Screenshots

**Custom Module Form View**

![Odoo Custom Module Form View](./images/01-custom-module-form-view.png)

**Custom Module Tree View**

![Odoo Custom Module Tree View](./images/02-custom-module-tree-view.png)

**Functional VAT Customer Invoice**

![Odoo VAT Invoice](./images/03-functional-vat-invoice.png)

---

## Day 2 — Automated Approvals, UAE VAT & Sales Order Validation

**Focus:** Business rule automation, financial calculations, and controlled Sales Order confirmation.

The second development stage extended the custom module with automated approval references, UAE VAT calculations, financial validations, and Sales Order approval enforcement.

### 1. Automated Approval Reference Generation

Implemented automatic reference generation using Odoo's sequence mechanism.

Example generated reference:

```text
APR/2026/0001
```

Technical implementation:
- Odoo `ir.sequence`.
- XML sequence configuration.
- `@api.model_create_multi`.
- Year-based approval reference generation.

### 2. UAE 5% VAT Calculation

Implemented automated 5% VAT calculations in AED.

Technical implementation:
- Computed fields using `@api.depends`.
- Automated VAT amount calculation.
- Total amount calculation.
- Positive amount validation using `@api.constrains`.

**Automated Sequence & VAT Calculation**

![Automated Approval Sequence and VAT Calculation](./Day2-Images/04-vat-computed-sequence-form.png)

### 3. Sales Order Approval Gate

Extended Odoo's standard `sale.order` model with a custom approval authorization mechanism.

**Business Rule:**

Sales Orders exceeding **AED 25,000** require sufficient approved authorization before confirmation.

Technical implementation:
- Added a filtered `Many2one` relationship to approved authorizations.
- Extended the standard Sales Order workflow.
- Overrode `action_confirm()`.
- Implemented server-side validation to prevent unauthorized confirmation.

**Sales Order Approval Validation**

![Sales Order Approval Gate](./Day2-Images/05-sale-order-approval-gate(2).png)

### 4. Custom QWeb PDF Approval Certificate

Developed a downloadable PDF certificate for client and document approvals.

Features:
- Generated approval reference.
- Client and authorization information.
- Itemized UAE VAT breakdown.
- Total amount information.
- Signature sections.
- Integration with the Odoo form Print menu.

**Sample Generated Certificate**

[View Client & Document Approval Certificate — APR/2026/0001](./Day2-Images/Approval_Certificate_APR_2026_0001.pdf)

---

## Day 3 — Additional Development & Implementation Evidence

**Focus:** Continued ERP project development and documentation.

Day 3 has been added to the repository, with a dedicated `Day3-Images/` directory containing its associated visual evidence.

This stage is included as part of the ongoing development journey, keeping the implementation documentation organized by day.

**Day 3 Resources**

- ![Customer Smart Button](./Day3-images/06-customer-smart-button.jpg)
- ![Scheduled Action Cron](./Day3-images/07-scheduled-action-cron.jpg)
- ![Auto Expired Approval](./Day3-images/08-auto-expired-approval.jpg)
- [View the complete project repository](https://github.com/MuhammadJamal553/odoo-erp-custom-workflows)

*The detailed Day 3 functionality and individual screenshot descriptions should be added here once the corresponding implementation details and filenames are verified.*

---

# 🔄 End-to-End ERP Business Workflows

Beyond the custom addon, the environment includes functional Odoo business workflows connecting Purchase, Inventory, Sales, and Customer Invoicing.

## 1. Purchase Management

- Create and manage Purchase Orders.
- Process incoming purchase receipts.
- Update inventory through stock movements.

## 2. Inventory Management

- Track product stock movements.
- Manage incoming and outgoing operations.
- Maintain inventory availability for sales operations.

## 3. Sales Management

- Create and manage Sales Orders.
- Link qualifying orders with approved authorizations.
- Enforce approval coverage before confirming qualifying orders.

## 4. Customer Invoicing

- Generate Customer Invoices from Sales workflows.
- Apply the configured 5% VAT calculation.
- Review invoice totals and tax breakdowns.

### Business Workflow

```text
          PURCHASE MANAGEMENT
                  |
                  v
            Purchase Order
                  |
                  v
           Incoming Receipt
                  |
                  v
          INVENTORY MANAGEMENT
                  |
                  v
           Available Stock
                  |
                  v
             SALES ORDER
                  |
                  v
       Approval Validation
                  |
          +-------+-------+
          |               |
          v               v
     Authorized       Not Authorized
          |               |
          v               v
    Confirm Order     Block Confirmation
          |
          v
    Customer Invoice
          |
          v
      UAE 5% VAT
          |
          v
     Invoice Total
```

---

# 🏗️ Custom Addon Architecture

**Module:** `enterprise_client_approval`

**Version:** `17.0.1.4.0`

The custom addon extends Odoo's standard functionality using Python models, XML views, security configuration, automated sequences, and QWeb reporting.

## Core Technical Components

| Component | Implementation | Purpose |
|---|---|---|
| Python Models | `models/client_approval.py` | Approval business logic |
| Sales Inheritance | `models/sale_order.py` | Sales Order approval validation |
| XML Views | `views/client_approval_views.xml` | Custom interface and workflow |
| Sales Views | `views/sale_order_views.xml` | Approval authorization integration |
| Sequence Data | `data/ir_sequence_data.xml` | Automated approval references |
| Security | `security/security.xml` | Role and group definitions |
| Access Control | `security/ir.model.access.csv` | Model-level permissions |
| QWeb Reporting | `report/client_approval_report.xml` | PDF approval certificates |

## Python & Odoo ORM Concepts

The implementation uses:

- `@api.model_create_multi` for record creation and sequence generation.
- `@api.depends` for computed VAT and financial fields.
- `@api.constrains` for business validation.
- `Many2one` relationships for authorization linking.
- Model inheritance to extend standard Odoo functionality.
- Method overriding for Sales Order confirmation control.
- `AccessError` for server-side authorization enforcement.
- `mail.thread` for tracking and audit history.

## Role-Based Access Control

The addon separates responsibilities between two roles:

| Role | Permissions |
|---|---|
| Approval User | Create and submit approval requests |
| Approval Manager | Approve, reject, and delete approval records |

Security is implemented using:
- Odoo security groups.
- XML button visibility restrictions.
- Access Control Lists (ACLs).
- Server-side access checks.
- Python `AccessError` validation.

This ensures that access restrictions are enforced at both the interface and server levels.

---

# 🐳 Docker & Deployment Architecture

The project uses Docker Compose to orchestrate Odoo 17 and PostgreSQL 15.

### Architecture

```text
               LOCAL DEVELOPMENT ENVIRONMENT
                           |
                    Docker Compose
                           |
              +------------+------------+
              |                         |
              v                         v
        ODOO WEB SERVER             POSTGRESQL
          Odoo 17.0                   PostgreSQL 15
              |                         |
              |                         |
       Port 8069:8069              Database Storage
              |
              v
       Custom Addons Mount
        ./addons
              |
              v
    enterprise_client_approval
```

### Container Configuration

| Component | Configuration |
|---|---|
| Odoo Image | `odoo:17.0` |
| PostgreSQL Image | `postgres:15` |
| Odoo Port | `8069` |
| Database Service | `db` |
| Web Service | `web` |
| Addon Mount | `./addons:/mnt/extra-addons` |
| Database Volume | `odoo-db-data` |
| Odoo Data Volume | `odoo-web-data` |

### Persistent Storage

Docker volumes are used to preserve:
- PostgreSQL database data.
- Odoo application data.

The custom addons directory is mounted directly into the Odoo container to support local development and addon updates.

---

# ⚙️ Installation & Setup

## Prerequisites

Install the following:

- Docker Desktop
- Docker Compose
- Git
- A web browser

## 1. Clone the Repository

```bash
git clone https://github.com/MuhammadJamal553/odoo-erp-custom-workflows.git

cd odoo-erp-custom-workflows
```

## 2. Start the ERP Environment

```bash
docker compose up -d
```

This starts:
- Odoo 17.0
- PostgreSQL 15

## 3. Check Container Status

```bash
docker compose ps
```

## 4. Access Odoo

Open the following address in your browser:

```text
http://localhost:8069
```

Complete the initial Odoo database setup if required.

## 5. Inspect Application Logs

```bash
docker compose logs -f web
```

To inspect PostgreSQL logs:

```bash
docker compose logs -f db
```

## 6. Stop the Environment

```bash
docker compose down
```

To remove containers and persistent database volumes when intentionally resetting the environment:

```bash
docker compose down -v
```

**Warning:** The `-v` option deletes the associated persistent Docker volumes, including database data. Use it only when you intend to reset the environment.

---

# 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Odoo 17.0 | ERP platform and business workflows |
| Python | Custom business logic and backend development |
| XML | Views, menus, security, sequences and reports |
| PostgreSQL 15 | Relational database |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Odoo ORM | Database operations and model relationships |
| QWeb | PDF report generation |
| Git & GitHub | Source control and documentation |

---

# 📂 Repository Structure

```text
odoo-erp-custom-workflows/
│
├── addons/
│   └── enterprise_client_approval/
│       ├── models/
│       │   ├── client_approval.py
│       │   └── sale_order.py
│       │
│       ├── views/
│       │   ├── client_approval_views.xml
│       │   └── sale_order_views.xml
│       │
│       ├── data/
│       │   └── ir_sequence_data.xml
│       │
│       ├── security/
│       │   ├── security.xml
│       │   └── ir.model.access.csv
│       │
│       └── report/
│           └── client_approval_report.xml
│
├── images/
│   ├── 01-custom-module-form-view.png
│   ├── 02-custom-module-tree-view.png
│   └── 03-functional-vat-invoice.png
│
├── Day2-Images/
│   ├── 04-vat-computed-sequence-form.png
│   ├── 05-sale-order-approval-gate(2).png
│   └── Approval_Certificate_APR_2026_0001.pdf
│
├── Day3-Images/
│   └── [Day 3 implementation screenshots and assets]
│
├── docker-compose.yml
└── README.md
```

*The structure illustrates the documented project components. The Day 3 directory is represented without assuming filenames that have not been verified.*

---

# 🔐 Security & Business Validation

Security and validation are important parts of the custom ERP implementation.

The project includes:

- Role-based approval permissions.
- Server-side authorization checks.
- Restricted approval actions.
- Sales Order confirmation validation.
- Positive amount constraints.
- Approval authorization relationships.
- Activity tracking using Odoo chatter.
- Controlled access to approval records.

The Sales Order approval gate provides an additional business control before qualifying transactions can proceed.

---

# 📈 Development Progress

| Development Stage | Focus | Status |
|---|---|---|
| Day 1 | Odoo module foundation and approval workflow | Completed |
| Day 2 | Automated references, VAT, Sales Order validation and PDF reporting | Completed |
| Day 3 | Additional development and implementation assets | Added |

**Project documentation: 3 development days.**

---

# 📚 Skills Demonstrated

| Category | Skills |
|---|---|
| ERP Development | Odoo 17 customization |
| Backend Development | Python |
| Frontend Customization | XML Views |
| Database Management | PostgreSQL |
| Business Logic | Odoo ORM and model inheritance |
| Financial Automation | UAE 5% VAT calculations |
| Workflow Automation | Approval states and automated sequences |
| Security | ACLs, security groups, AccessError |
| Reporting | QWeb PDF reports |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Version Control | Git and GitHub |

---

# 🎯 Future Development Roadmap

Potential future improvements include:

- Automated testing for custom business workflows.
- Expanded approval workflows and configurable approval limits.
- Additional financial validation rules.
- Enhanced audit reporting.
- Automated deployment pipelines.
- Production-oriented Docker configuration.
- Additional Odoo module integrations.
- Improved technical documentation and architecture diagrams.

---

# 👨‍💻 About

**Muhammad Jamal Khan**

BS Computer Science graduate focused on developing practical skills in ERP Development, Python Programming, Cloud Computing, DevOps, and Business Process Automation.

This project demonstrates practical experience in deploying Odoo, customizing ERP workflows, developing Python/XML addons, implementing business validation, and managing containerized application environments.

### Core Technical Interests

- ERP Development & Customization
- Odoo 17
- Python & XML
- PostgreSQL
- Docker & Containerization
- Business Process Automation
- Cloud Engineering & DevOps

### Connect

- **GitHub:** [MuhammadJamal553](https://github.com/MuhammadJamal553)
- **Project Repository:** [Odoo ERP Custom Workflows](https://github.com/MuhammadJamal553/odoo-erp-custom-workflows)

---

⭐ If you find this project useful, feel free to explore the repository and its implementation.

**Build. Customize. Automate. Validate.**
