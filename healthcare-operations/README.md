# Healthcare Operations Projects

Tools for patient scheduling, institutional knowledge, quality governance, documentation, equipment workflows, record digitisation and inventory.

## Sunshine Dental Booking
**Repository:** [bewayo2/SunshineDentalBooking](https://github.com/bewayo2/SunshineDentalBooking) · **Status:** Easy!Appointments adaptation; private; deployment acceptance not established

Dental appointment scheduling and operational workflow work built on the open-source Easy!Appointments platform. Project documentation covers patient identity and family booking, guardian authorization, staff accounts, appointment changes, notification controls and recalls. Integrated acceptance instructions record successful isolated test runs with fictional data. Live production delivery, external-mail verification and compliance approval are separate acceptance steps.

**Technology:** PHP, MySQL, JavaScript, Easy!Appointments, Docker/Playwright test environment

---

## IRMA: Institutional Resource Management and Assistance
**Repository:** [bewayo2/IRMA](https://github.com/bewayo2/IRMA) · **Status:** In development and unvalidated; private

Self-hosted institutional knowledge platform initially intended for St. Jude Hospital in Saint Lucia. Its documented modules include IRMA Studio for controlled source processing and review, IRMA Insights for evaluation and Ask IRMA for source-cited information retrieval. A guarded administrator-controlled route for publishing preapproved documents exists in code. The 14 November 2026 Block 4 audit says integration and security work remains incomplete and unvalidated. Institutional acceptance or deployment has not been established.

**Technology:** Python/FastAPI, React/TypeScript, PostgreSQL/pgvector, optional OpenAI integration

---

## RoomManager / Procedure Manager
**Repository:** [bewayo2/RoomManager](https://github.com/bewayo2/RoomManager) · **Status:** In development; private

Inventory and procedure management with item definitions, FEFO stock handling, purchase orders, procedure consumption, stock adjustments and reporting. The repository explicitly lists AI label extraction and invoice matching as planned rather than completed features.

**Technology:** TypeScript, Express, React, Firebase Firestore

---

## Scan Progress Tracker
**Repository:** [bewayo2/ScanProgressTracker](https://github.com/bewayo2/ScanProgressTracker) · **Status:** Application code; private

Flask reporting tool that surveys PDF scan folders and generates volume, shift, performance and weekend-adjusted completion reports, with charts and PDF export.

**Technology:** Python, Flask, Chart.js

---

## SJH Equipment Commissioning
**Repository:** [bewayo2/SJHEquipmentCommissioning](https://github.com/bewayo2/SJHEquipmentCommissioning) · **Status:** Application code; private

React app with room equipment checklists, biomedical screens/reports, item search, supplier register, and bill-of-quantities/reference views. Actual institutional rollout has not been verified.

**Technology:** React, Vite, JavaScript

---

## SJH Swimlane Generator
**Repository:** [bewayo2/SJHSwimlaneGenerator](https://github.com/bewayo2/SJHSwimlaneGenerator) · **Status:** Web tool; private

Browser-based generator for swimlane and process diagrams from workflow descriptions.

**Technology:** HTML, JavaScript

---

## AI OCR Sorter
**Repository:** [bewayo2/AIOCRSorter](https://github.com/bewayo2/AIOCRSorter) · **Status:** Processing script; private

Local PDF-processing pipeline that extracts hospital numbers, creates bookmarks, and splits and groups scanned pages by identifiers. Contains Qwen vision and document-processing dependencies; no general classifier validation is claimed.

**Technology:** Python, PDF tools, Qwen2-VL

---

## SentinelQG
**Repository:** [bewayo2/SentinelQG](https://github.com/bewayo2/SentinelQG) · **Status:** Application code; private

C#/.NET healthcare quality and governance software, with supporting service, test and infrastructure directories. Features relate to quality management, audits and incident processes, but deployment and completeness require confirmation.

**Technology:** C#, .NET

---

## SJH Org Chart (single-file)
**Repository:** [bewayo2/SJHOrgchart](https://github.com/bewayo2/SJHOrgchart) · **Status:** Web visualisation; private

HTML/JavaScript organisational chart for St Jude Hospital, using Google Charts.

**Technology:** HTML, JavaScript

---

## SJH Org Chart (full-stack)
**Repository:** [bewayo2/sjh-org-chart](https://github.com/bewayo2/sjh-org-chart) · **Status:** Separate application; private

Client/server organisational-chart project with a Prisma-backed server and PNG generation scripts. Distinct from the single-file chart.

**Technology:** TypeScript, Node.js, Prisma

---

## Inventory Matching
**Repository:** [bewayo2/Inventorymatching](https://github.com/bewayo2/Inventorymatching) · **Status:** Empty placeholder; private

No files were found on the default branch. The repository cannot substantiate a working matching or reconciliation function.



---

*Most earlier projects reviewed 9 November 2026; Sunshine Dental Booking documentation reviewed 6 December 2026. Project descriptions do not assert clinical validation, institutional adoption or production readiness unless separately evidenced.*
