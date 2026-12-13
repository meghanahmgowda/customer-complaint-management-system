# Customer Complaint Management System (CCMS)

A web-based **Customer Complaint Management System** built as a single-file application (`index.html`) with role-based access control, queue management, customer notifications, AI pre-submission complaint analysis, dashboard KPIs, audit logs, and CSV report exports.

## Folder Structure

Place `index.html`, `README.md`, and `.gitignore` inside your project folder:

```text
customer-complaint-management-system/
├── .gitignore
├── README.md
└── index.html
```

## Key Features

- **Authentication & Registration:** Sign in or register a new account (`admin`, `user`, or `customer`) with automatic fallback storage in sandboxed/private windows.
- **Role-Based Visibility & Queue Workflow:**
  - **Admin (`megha`):** Full system visibility, ticket assignment, reports, user management, list management, and organization/SLA settings.
  - **System Users (`user`):** View all customer support tickets in the queue, work/update complaints, and send ticket notifications.
  - **Customers (`customer`):** Submit complaints into the queue, view only their own tickets, and receive assignment/status notifications.
- **AI Complaint Analyzer Chatbot:** Analyzes complaint drafts prior to submission and suggests department, category, subcategory, and priority.
- **Dashboard, Audit Logs & CSV Export:** Track KPIs, status/priority/department breakdowns, 7-day trends, SLA attention items, audit logs, and export filtered reports to CSV.

## How to Run Locally

Open `index.html` directly in any modern web browser, or serve the folder locally:

```bash
# Using Python 3
python -m http.server 8080
```

Then visit `http://localhost:8080` in your browser.

## Push to Git

```bash
git init
git add .
git commit -m "Initial commit: Customer Complaint Management System"
git branch -M main
git remote add origin <YOUR_REPOSITORY_URL>
git push -u origin main
```
