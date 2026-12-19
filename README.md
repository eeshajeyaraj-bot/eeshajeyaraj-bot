<div align="center">
  <img src="assets/header.svg" alt="Eesha Bharathy — Thoughtful software, grounded in data." width="100%">
</div>

<p align="center">
  I'm an <strong>Information Technology undergraduate</strong> who builds full-stack web applications and is growing into data analytics.<br>
  My projects explore two things I care about: making collaboration easier, and helping people learn from their own decisions.
</p>

<table align="center">
  <tr>
    <td><strong>Builds</strong></td>
    <td>Full-stack web apps with React, TypeScript and Supabase</td>
  </tr>
  <tr>
    <td><strong>Learning</strong></td>
    <td>Data analytics with Python, SQL, pandas and NumPy</td>
  </tr>
  <tr>
    <td><strong>Looking for</strong></td>
    <td>Internships in data analytics, data science and software engineering</td>
  </tr>
</table>

<p align="center">
  <a href="#about-me"><img src="assets/nav-about-me.svg" alt="01 About Me" width="48%"></a>
  <a href="#featured-projects"><img src="assets/nav-featured-projects.svg" alt="02 Featured Projects" width="48%"></a>
  <a href="#technical-skills"><img src="assets/nav-technical-skills.svg" alt="03 Technical Skills" width="48%"></a>
  <a href="#achievements"><img src="assets/nav-achievements.svg" alt="04 Achievements" width="48%"></a>
  <a href="#certifications"><img src="assets/nav-certifications.svg" alt="05 Certifications" width="48%"></a>
  <a href="#lets-connect"><img src="assets/nav-lets-connect.svg" alt="06 Let's Connect" width="48%"></a>
</p>

<p align="center">
  <sub><a href="#about-me">About</a> · <a href="#featured-projects">Projects</a> · <a href="#technical-skills">Skills</a> · <a href="#achievements">Achievements</a> · <a href="#certifications">Certifications</a> · <a href="#lets-connect">Connect</a></sub>
</p>

<img src="assets/divider.svg" alt="" width="100%">

## About Me

I learn best by building, testing and improving real things. I enjoy moving between the experience a person has on screen and the engineering underneath it: how a feature feels, how its data moves, and what happens when something goes wrong.

Right now my work sits at the intersection of **full-stack product development**, **data-informed problem solving** and **useful AI features**. I value clear communication, thoughtful interfaces and steady iteration over technology for its own sake.

<img src="assets/divider.svg" alt="" width="100%">

## Featured Projects

*Two projects that show what I can build end to end. Each links to the code, so you can check the implementation yourself.*

### 01 · StudyVerse <sub>solo project</sub>

<a href="https://github.com/eeshajeyaraj-bot/StudyVerse"><img src="assets/cover-studyverse.svg" alt="StudyVerse — a collaborative study workspace" width="100%"></a>

<sub>Concept illustration of the product, drawn from its real features. It is not a screenshot.</sub>

**A collaborative study workspace that keeps focus sessions, shared resources and conversation in one place, instead of scattering them across separate apps.**

| | |
|:--|:--|
| **What it does** | Subject-based study rooms, direct and room chat with image, video, audio and file sharing, a focus timer with session history, tasks, a calendar, flashcard decks and an AI study assistant. |
| **Engineering** | Protected routes and Supabase Auth, realtime chat with presence and typing indicators, file storage, a Postgres schema built from ordered SQL migrations with row-level security, and a GitHub Actions pipeline that lints and builds on every push to main. |
| **Built with** | React 19 · Vite · Recharts · Supabase (Auth, Postgres, Realtime, Storage, Edge Functions) · Vercel |

<p>
  <a href="https://study-verse-sable.vercel.app"><strong>Open the live app ↗</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/eeshajeyaraj-bot/StudyVerse"><strong>Read the code ↗</strong></a>
</p>

<details>
<summary><strong>How it fits together · architecture and where to look in the code</strong></summary>

<br>

```mermaid
flowchart LR
    A[React app] --> B[Protected routes]
    B --> C[Supabase Auth]
    A --> D[Rooms and chat]
    D --> E[(Postgres + RLS)]
    D --> F[Realtime channels]
    A --> G[Media sharing]
    G --> H[Supabase Storage]
    A --> I[Timer and analytics]
    I --> E
    A --> J[Study assistant]
    J --> K[Edge Function]
    K --> L[LLM API]
```

| Look at | To see |
|:--|:--|
| [`src/App.jsx`](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/App.jsx) | Route map and protected-route shell |
| [`src/components/RoomView.jsx`](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/components/RoomView.jsx) | The room experience |
| [`src/components/MediaComposer.jsx`](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/components/MediaComposer.jsx) | Attachments, camera capture and voice messages |
| [`src/pages/Analytics.jsx`](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/pages/Analytics.jsx) | Study-session analytics |
| [`supabase/functions/study-assistant`](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/supabase/functions/study-assistant/index.ts) | Authenticated Edge Function with input validation |
| [`supabase/migrations`](https://github.com/eeshajeyaraj-bot/StudyVerse/tree/main/supabase/migrations) | The schema and its security policies |

</details>

<br>

### 02 · CrisisCoach <sub>team project</sub>

<a href="https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-"><img src="assets/cover-crisiscoach.svg" alt="CrisisCoach — scenario-based decision practice" width="100%"></a>

<sub>Concept illustration of the product flow. It is not a screenshot.</sub>

**A scenario-based practice app that turns a decision into feedback, and a session into a reflection.**

| | |
|:--|:--|
| **What it does** | 60 multiple-choice emergency scenarios across 12 categories, such as road accidents, fire, medical emergencies and laboratory safety. After each answer, an AI coach explains the reasoning and a realistic consequence. A confidence meter, a decision-pattern insight and an after-action report bring the session together. |
| **Engineering** | A Supabase Edge Function that verifies the caller's session and validates input before calling the model, feedback returned as structured JSON, every decision logged to Postgres, per-category progress tracking, and a report built from the stored decisions. |
| **Built with** | React 18 · TypeScript · Vite · Tailwind CSS · shadcn/ui · Supabase (Auth, Postgres, Edge Functions) · Gemini 2.5 Flash |

<p>
  <a href="https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-"><strong>Read the code ↗</strong></a>
</p>

<details>
<summary><strong>How it fits together · architecture and where to look in the code</strong></summary>

<br>

```mermaid
flowchart LR
    A[React + TypeScript UI] --> B[Scenario and quiz flow]
    B --> C[Supabase Auth session]
    C --> D[evaluate-answer Edge Function]
    D --> E[Verify user]
    E --> F[AI model]
    F --> G[Structured feedback JSON]
    G --> H[(decision_logs)]
    H --> I[After-action report]
```

| Look at | To see |
|:--|:--|
| [`src/data/scenarios.ts`](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/src/data/scenarios.ts) | The scenario content model |
| [`src/pages/Quiz.tsx`](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/src/pages/Quiz.tsx) | The decision flow |
| [`supabase/functions/evaluate-answer`](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/supabase/functions/evaluate-answer/index.ts) | Auth check, input validation and the AI call |
| [`src/pages/AfterActionReport.tsx`](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/src/pages/AfterActionReport.tsx) | The report assembled from stored decisions |
| [`src/components/training`](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/tree/main/src/components/training) | Confidence meter, consequence display and pattern insight |

</details>

<br>

### More work

| Repository | What it is |
|:--|:--|
| [My Portfolio](https://github.com/eeshajeyaraj-bot/My-Portfolio) | A single-page personal website in HTML, CSS and JavaScript, with a light and dark theme. |
| [Python Practice](https://github.com/eeshajeyaraj-bot/placements) | Training-day problem sets with solutions: conditionals, loops, digit manipulation, number properties and strings. |

<img src="assets/divider.svg" alt="" width="100%">

## Technical Skills

*Grouped by what I use them for. The last column shows where you can see the work.*

| Focus | Technologies | See it in |
|:--|:--|:--|
| **Programming languages** | Python · Java · JavaScript · TypeScript · C | [Python Practice](https://github.com/eeshajeyaraj-bot/placements), [StudyVerse](https://github.com/eeshajeyaraj-bot/StudyVerse), [CrisisCoach](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-) |
| **Frontend** | React · Vite · Tailwind CSS · HTML · CSS · Recharts | StudyVerse, CrisisCoach, My Portfolio |
| **Backend** | Supabase Auth, Realtime and Storage · Deno Edge Functions | StudyVerse, CrisisCoach |
| **Databases** | PostgreSQL · SQL migrations · row-level security | StudyVerse, CrisisCoach |
| **Data analytics** | pandas · NumPy · Excel · SQL | Job simulations and coursework |
| **Tools** | Git · GitHub · GitHub Actions · ESLint · Vercel · VS Code | StudyVerse (CI and deployment) |

<img src="assets/divider.svg" alt="" width="100%">

## Achievements

- **Smart India Hackathon** · KernelSense, a finalist project exploring acoustic monitoring for stored-grain insect detection.
- **NIDAR VEGAPilot** · concept development for confidence-aware navigation.
- **GENESIS startup pitch competition, Coimbatore** · presented ideas including an IoT-based pollution monitoring system for the Noyyal River.
- **Valkey User Group Chennai** · attended the inaugural meetup (June 2026).

<img src="assets/divider.svg" alt="" width="100%">

## Certifications

| Credential | Focus |
|:--|:--|
| **Deloitte** · Data Analytics Job Simulation | Data analysis and business reporting |
| **BCG** · Data Science Job Simulation | Data science problem solving |
| **HackerRank** · SQL (Basic), Node (Basic) | Query writing and server-side JavaScript fundamentals |
| **Infosys Springboard** · Python certifications | Python programming |
| **Anthropic** · Claude 101, Claude Code 101 | Working with AI assistants and AI-assisted development |

<img src="assets/divider.svg" alt="" width="100%">

## Let's Connect

<img src="assets/connect.svg" alt="Let's build something thoughtful. Open to internships in data analytics, data science and software engineering." width="100%">

<table align="center">
  <tr>
    <td align="center"><a href="https://www.linkedin.com/in/eesha-bharathy-j-79818832b"><strong>LinkedIn ↗</strong></a></td>
    <td align="center"><a href="https://github.com/eeshajeyaraj-bot/My-Portfolio"><strong>Portfolio ↗</strong></a></td>
    <td align="center"><a href="mailto:eeshajeyaraj@gmail.com"><strong>Email ↗</strong></a></td>
    <td align="center"><a href="https://github.com/eeshajeyaraj-bot"><strong>GitHub ↗</strong></a></td>
  </tr>
</table>

<p align="center">
  <img src="assets/monogram.svg" alt="EB." width="44"><br>
  <sub>Built with curiosity · improved through practice</sub>
</p>
