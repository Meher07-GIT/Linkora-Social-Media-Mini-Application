<div align="center">

# Linkora

### Social Media Mini Application

**Connect. Share. Belong.**

A campus-oriented social networking mini application for students, faculty, clubs and small communities.

![Frontend](https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JS-E34F26)
![UI](https://img.shields.io/badge/UI-Bootstrap-7952B3?logo=bootstrap&logoColor=white)
![Backend](https://img.shields.io/badge/Backend-Flask%20%2F%20Django-000000?logo=flask)
![Database](https://img.shields.io/badge/Database-MySQL-4479A1?logo=mysql&logoColor=white)
![Project](https://img.shields.io/badge/Project-Software%20Engineering%20PBL-6366F1)
![Status](https://img.shields.io/badge/Status-Prototype%20%2F%20Documentation-F59E0B)

**[Report](01_Documentation/) · [Presentation](02_Presentation/) · [Code Snippets](03_Source_Code_Snippets/) · [API Reference](04_API_Documentation/) · [Team](#project-team)**

VVITU • CSE (Artificial Intelligence & Machine Learning) • 2026–27

</div>

---

## Table of Contents

- [Overview](#overview)
- [At a glance](#at-a-glance)
- [Repository contents](#repository-contents)
- [How to use this repository](#how-to-use-this-repository)
- [Technology stack](#technology-stack)
- [Target architecture](#target-architecture)
- [Project status](#project-status)
- [Roadmap](#roadmap)
- [Important implementation note](#important-implementation-note)
- [Limitations](#limitations)
- [Project team](#project-team)
- [How to upload to GitHub](#how-to-upload-to-github)

---

## Overview

**Linkora** is a campus-oriented social networking mini application designed for students, faculty, clubs and small communities. It aims to give a college community one place to connect, share updates and build a sense of belonging.

This repository is the academic submission for the Software Engineering PBL. It contains the project report, the presentation, and code and API examples organized from the report.

## At a glance

| | |
| --- | --- |
| **Project** | Linkora – Social Media Mini Application |
| **Tagline** | Connect. Share. Belong. |
| **Audience** | Students, faculty, clubs and small campus communities |
| **Type** | Software Engineering PBL (academic submission) |
| **Current stage** | Interface prototype with sample/demo data; backend planned |
| **Institution** | VVITU, Department of CSE (AI & ML) |
| **Academic year** | 2026–27 |

## Repository contents

```text
Linkora-Social-Media-Mini-Application/
├── 01_Documentation/          # PBL project report (PDF)
├── 02_Presentation/           # Project presentation (PPTX)
├── 03_Source_Code_Snippets/   # Sample code extracts from the report
├── 04_API_Documentation/      # API endpoint reference from the report
└── README.md
```

| Folder | Description |
| --- | --- |
| `01_Documentation/` | PBL project report (PDF) |
| `02_Presentation/` | Project presentation (PPTX) |
| `03_Source_Code_Snippets/` | Sample code extracts documented in the project report |
| `04_API_Documentation/` | API endpoint reference documented in the project report |

## How to use this repository

| If you want to… | Open |
| --- | --- |
| Understand the project, requirements and design | `01_Documentation/` |
| See the project summary slides | `02_Presentation/` |
| Look at sample code from the report | `03_Source_Code_Snippets/` |
| Review the planned API endpoints | `04_API_Documentation/` |

## Technology stack

Technologies as described in the project report:

| Layer | Technology |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| UI framework | Bootstrap |
| Backend | Python Flask / Django (the report presents both as options and includes a Flask sample) |
| Database | MySQL |
| Authentication | Session-based login with password hashing |
| Tools | VS Code, Git/GitHub, Postman, Selenium |

## Target architecture

The intended architecture based on the stack described in the report. This is a design target, not a running system.

```mermaid
flowchart TD
    U[Students / Faculty / Clubs] --> UI[HTML + CSS + JavaScript + Bootstrap]
    UI --> API[Flask / Django backend and REST API]
    API --> AUTH[Session-based authentication]
    API --> DB[(MySQL)]
```

## Project status

| Area | Status |
| --- | --- |
| Project report and presentation | ✅ Completed |
| Interface prototype (sample/demo data, browser local-storage preferences) | ✅ Described in the report |
| Code snippets and API examples | ✅ Included as reference |
| Backend and MySQL integration | 🔜 Planned next increment |
| Real authentication | 🔜 Planned next increment |
| Complete messaging and notifications | 🔜 Planned next increment |
| Reporting and moderation | 🔜 Planned next increment |

## Roadmap

- [x] Project report
- [x] Project presentation
- [x] Interface prototype with sample/demo data
- [x] Reference code snippets and API documentation
- [ ] Backend and MySQL integration
- [ ] Real authentication with password hashing
- [ ] Complete messaging and notifications
- [ ] Reporting and moderation
- [ ] Testing of implemented APIs (Postman, Selenium)

## Important implementation note

> ⚠️ **The complete runnable application source code was not included among the uploaded files.**

This repository contains the submitted report and presentation, along with code and API examples extracted and organized from the report. The report describes the Linkora interface as a prototype using sample/demo data and browser local-storage preferences. It identifies backend and MySQL integration, real authentication, complete messaging/notifications, reporting and moderation as next increments.

The files in `03_Source_Code_Snippets/` are therefore **reference snippets, not a complete deployable application**. Do not describe the planned APIs as live endpoints unless they have actually been implemented and tested.

## Limitations

- No complete runnable application is included in this repository.
- The prototype uses sample/demo data and browser local storage, not a real database.
- Planned APIs are documented for reference and are not live endpoints.
- Real authentication, full messaging/notifications, reporting and moderation are not yet implemented.

## Project team

| S. No. | Name |
| :---: | --- |
| 1 | K. Sasikiran |
| 2 | K. Jahnavi Meher |
| 3 | K. Sai Swapna |
| 4 | K. Sivaji |
| 5 | K. Siva Krishna |

| | |
| --- | --- |
| **Institution** | VVITU, Department of CSE (AI & ML) |
| **Course** | Software Engineering, II B.Tech – I Semester, 2026–27 |
| **Project guide** | Mr. T. Niranjan, Assistant Professor |

## How to upload to GitHub

1. Extract this ZIP file.
2. Open GitHub and create a new repository named `Linkora-Social-Media-Mini-Application`.
3. Choose Public or Private as required by your course.
4. Upload the extracted folders and files, or use Git to push the project:

   ```bash
   git init
   git add .
   git commit -m "Add Linkora PBL submission"
   git branch -M main
   git remote add origin https://github.com/<your-username>/Linkora-Social-Media-Mini-Application.git
   git push -u origin main
   ```

5. Confirm that the README appears on the repository home page.

---

<div align="center">

Developed as a Software Engineering PBL academic submission · VVITU · CSE (AI & ML) · 2026–27

</div>
