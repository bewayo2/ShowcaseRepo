# Healthcare Systems and Applied Technology

**A curated portfolio of healthcare systems work, supported by a [selected technical project inventory](PROJECT_INVENTORY.md).**

My work examines healthcare organizations as interconnected systems. Performance depends on how people, roles, workflows, information, governance and technology fit together. This selection highlights projects that explore those connections through operational systems, institutional knowledge tools and applied AI.

Maintained by [@bewayo2](https://github.com/bewayo2). Projects include applications, experiments, prototypes and open-source adaptations at different stages of development. The descriptions distinguish documented code from plans and verified outcomes.

**Navigate:** [Featured work](#featured-healthcare-systems-work) · [Selected inventory](PROJECT_INVENTORY.md) · [Technical categories](#technical-categories) · [Evidence and limitations](#evidence-and-limitations)

---

## Featured healthcare systems work

Selected for their relevance to how healthcare organizations manage information, coordinate work, make decisions and maintain accountability. Inclusion does not imply deployment or clinical approval.

### Institutional knowledge and governance

#### [IRMA: Institutional Resource Management and Assistance](PROJECT_INVENTORY.md#irma-institutional-resource-management-and-assistance)
**[Repository](https://github.com/bewayo2/IRMA): Private · In development · Not validated**

- **Problem:** Staff need reliable access to institutional documents while administrators manage versions, source integrity, permissions and review.
- **Approach:** A self-hosted knowledge platform initially intended for St. Jude Hospital in Saint Lucia. Its documented scope includes source intake and review (IRMA Studio), evaluation tools (IRMA Insights) and source-cited question answering (Ask IRMA). A guarded administrator-controlled publishing route for preapproved source material exists in code.
- **Organizational connection:** Knowledge management, information ownership, governance and the decisions made from institutional guidance.
- **Evidence:** The repository's 14 November 2026 Block 4 audit explicitly states that integration and security work remains **incomplete and unvalidated**. Institutional acceptance and deployment are not established.

#### [BHS Knowledge Base Sync](PROJECT_INVENTORY.md#bhs-knowledge-base-sync)
**[Repository](https://github.com/bewayo2/BHSKnowledgebasesync): Private · Automation code**

- **Problem:** AI-supported information services need current, controlled source material.
- **Approach:** A documented process for selecting source documents from a curated Google Drive library, tracking changes and synchronizing eligible files to an AI vector store.
- **Organizational connection:** Curation and control of information before it is used for AI-supported work. Runtime reliability and institutional use are not independently verified.

### Healthcare operations and readiness

#### Sunshine Dental: Practice website and appointment booking
**[Website repository](https://github.com/bewayo2/SunshineDentalSite) · [Booking repository](https://github.com/bewayo2/SunshineDentalBooking) · Both private; development and release acceptance are separate**

- **Problem:** A dental practice needs accessible service information and a dependable path from appointment requests to staff coordination and patient communication.
- **Approach:** An Astro/TypeScript website with WordPress-managed content and Cloudflare Pages builds, alongside a booking system adapted from the open-source Easy!Appointments platform. The booking work documents family appointments, patient identity and guardian authorization, staff access, reminders and appointment management.
- **Organizational connection:** Patient access, reception workflows, consent, information quality and how a clinical service coordinates bookings across people and systems.
- **Evidence:** The booking repository records passing integrated tests in an isolated environment, including test email delivery and fictional data. Those results do **not** establish production acceptance, live patient deployment or institutional compliance. The website documentation also distinguishes preview and live content/deployment checks. Upstream Easy!Appointments functionality is attributed to its original project.

#### [ScanAuditor](PROJECT_INVENTORY.md#scanauditor)
**[Repository](https://github.com/bewayo2/scanauditor): Private · Desktop application code**

- **Problem:** Scanning a medical record does not automatically establish legibility, correct identification or information quality.
- **Approach:** A local-first PDF audit pipeline using OCR and visual analysis, deterministic identity and date checks, review queues and audit evidence.
- **Organizational connection:** Quality control, exception management and human responsibility during digitization. The tool does not independently establish completeness against paper originals or authorize their disposal.

#### [SJH Equipment Commissioning](PROJECT_INVENTORY.md#sjh-equipment-commissioning)
**[Repository](https://github.com/bewayo2/SJHEquipmentCommissioning): Private · Application code**

- **Problem:** Hospital readiness involves equipment, rooms, suppliers and completion checks across multiple teams.
- **Approach:** An application with room checklists, equipment views, supplier references and reporting features.
- **Organizational connection:** Coordination, visibility and accountability in preparing clinical services. Institutional deployment has not been verified.

#### [RoomManager](PROJECT_INVENTORY.md#roommanager)
**[Repository](https://github.com/bewayo2/RoomManager): Private · In development**

- **Problem:** Clinical procedures depend on material availability, purchasing, stock rotation and accurate consumption records.
- **Approach:** Item master data, FEFO stock handling, purchasing, receiving, procedure consumption logging, adjustments and reporting.
- **Organizational connection:** The relationship between clinical work and resource management. AI-assisted label scanning and invoice matching remain planned features.

### Clinical information systems and decision support

#### [EMR Select](PROJECT_INVENTORY.md#emr-select)
**[Repository](https://github.com/bewayo2/EMRSelect): Private · Decision-support application code**

- **Problem:** Choosing an electronic medical record system requires structured consideration of practice needs.
- **Approach:** A tool described as guiding selection through evaluation criteria.
- **Organizational connection:** Matching a digital system to operational requirements. Decision quality and deployment have not been independently tested.

Related work includes [Paradyme](PROJECT_INVENTORY.md#paradyme), a **public OpenEMR fork** whose inherited functionality is attributed to the upstream project, and clinical AI research prototypes such as [WoundCareAI](PROJECT_INVENTORY.md#woundcareai) and the [Sepsis Predictor](PROJECT_INVENTORY.md#sepsis-predictor). These prototypes are not presented as clinically validated care systems.

### Quality, accountability and evaluation

#### [SentinelQG](PROJECT_INVENTORY.md#sentinelqg)
**[Repository](https://github.com/bewayo2/SentinelQG): Private · Quality-governance codebase**

- **Problem:** Quality indicators, incidents, audits and corrective actions need reliable information and review mechanisms.
- **Approach:** A project described as supporting these healthcare quality-management activities.
- **Organizational connection:** Making governance operational through documentation, monitoring and follow-up. Feature completeness and production use are not independently verified.

Additional research and evaluation projects include [AUROC Demo](PROJECT_INVENTORY.md#auroc-demo), [BHS Flow Map Generator](PROJECT_INVENTORY.md#bhs-flow-map-generator) and [27Readiness](PROJECT_INVENTORY.md#27readiness).

---

## Technical categories

The selected inventory retains the previously approved projects and includes approved work outside healthcare. It distinguishes forks, experiments, partial implementations and placeholders. New repositories are not added automatically.

| Area | Category details |
|---|---|
| Healthcare AI and clinical research prototypes | [Healthcare AI](healthcare-ai/README.md) |
| Operations, readiness and institutional knowledge | [Healthcare Operations](healthcare-operations/README.md) |
| Clinical records and systems selection | [EMR and Clinical Integration](emr-systems/README.md) |
| Data, research and evaluation | [Data and Research](data-research/README.md) |
| Governance and security self-assessment | [Security and Compliance](security-compliance/README.md) |
| Automation and development utilities | [AI Productivity](ai-productivity/README.md) |
| Medical revenue and personal finance tools | [Finance and Revenue Operations](revenue-cycle/README.md) |
| Communication and publishing tools | [Marketing and Content](marketing-content/README.md) |
| Planning tools | [Goal and Project Management](goal-management/README.md) |

**[Selected technical project inventory: 57 approved repositories](PROJECT_INVENTORY.md)**

## Evidence and limitations

- **Approved portfolio inventory, checked 6 December 2026:** 57 project repositories, **2 public** and **55 private**. Counts exclude this portfolio index. Unapproved GitHub repositories are not listed or counted.
- **Private repositories:** GitHub pages require permission. Their public portfolio descriptions are summaries, not an opportunity for independent inspection of private code.
- **Project status:** Repository code and documentation are separate from runtime testing, operational acceptance, regulatory approval and clinical validation.
- **Attribution:** Open-source forks and adaptations are labelled and upstream features are not represented as original work.
- **Institutional context:** Describing a hospital-related tool does not establish institutional authorization, adoption or deployment.

Most earlier project summaries were reviewed 9 November 2026; repository visibility and IRMA documentation were reviewed 14 November 2026. The Sunshine Dental entries and approved-portfolio counts were reviewed 6 December 2026. See the [selected technical inventory](PROJECT_INVENTORY.md) for project-level evidence and qualifications.
