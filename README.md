<p align="center">
  <a href="https://eeshajeyaraj-bot.github.io/eeshajeyaraj-bot/"><img alt="One more chapter: a book with Eesha Bharathy on the cover, turning its pages" src="assets/book-preview.webp" width="420"></a>
</p>

<p align="center"><a href="https://eeshajeyaraj-bot.github.io/eeshajeyaraj-bot/"><strong>Turn the page: tap to enter my room →</strong></a></p>

## Table of contents

| Chapter | Title |
|:--:|:--|
| II | [The bookshelf: selected projects](#ii--the-bookshelf) |
| III | [The reference shelf: technical toolkit](#iii--the-reference-shelf) |
| IV | [About the author](#iv--about-the-author) |
| V | [Honourable mentions](#v--honourable-mentions) |
| VI | [Write to me](#vi--write-to-me) |

---

## II · The bookshelf

*Start with the problem, then follow the implementation.*

### Volume 1 · StudyVerse
[![StudyVerse — collaborative learning workspace](assets/studyverse-cover.svg)](https://github.com/eeshajeyaraj-bot/StudyVerse)

**A collaborative study workspace for focused learning, shared resources and real-time discussion.**

StudyVerse brings study rooms, live chat, media sharing and focus sessions into one place instead of scattering them across separate apps.

- **Product features:** subject-based rooms, direct and room chat, image/video/audio/file sharing, study timer, session history, notifications and analytics.
- **Engineering focus:** protected routes, account-aware authentication, real-time data, media storage and a component-based React application.
- **Built with:** React 19 · Vite · Supabase Auth, Postgres, Realtime & Storage · Vercel.

<p>
  <a href="https://study-verse-sable.vercel.app">Open the live application ↗</a> &nbsp;·&nbsp;
  <a href="https://github.com/eeshajeyaraj-bot/StudyVerse">Explore the repository ↗</a>
</p>

<details>
<summary><strong>Follow the implementation · architecture and source files</strong></summary>

```mermaid
flowchart LR
    A[React application] --> B[Protected routes and auth]
    B --> C[Supabase Auth]
    A --> D[Study rooms and chat]
    D --> E[Postgres]
    D --> F[Realtime]
    A --> G[Media sharing]
    G --> H[Supabase Storage]
    A --> I[Timer and analytics]
    I --> E
```

**Useful source files**

- [Application routes and shell](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/App.jsx)
- [Room experience](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/components/RoomView.jsx)
- [Media composer](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/components/MediaComposer.jsx)
- [Analytics page](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/pages/Analytics.jsx)
- [Authentication context](https://github.com/eeshajeyaraj-bot/StudyVerse/blob/main/src/context/AuthContext.jsx)

</details>

---

### Volume 2 · CrisisCoach
[![CrisisCoach — scenario-based decision practice](assets/crisiscoach-cover.svg)](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-)

**A scenario-based practice experience that turns decisions into feedback and reflection.**

CrisisCoach guides a learner through a scenario, evaluates a selected response, and presents structured feedback. Its after-action report brings decision history, patterns and learning points together.

- **Product features:** scenario categories, decision-based quizzes, AI-assisted feedback, decision logs, confidence meter and decision-pattern insights.
- **Engineering focus:** authenticated requests, a Supabase Edge Function, structured AI responses and a report assembled from stored decision history.
- **Built with:** React · TypeScript · Vite · Supabase Auth & Postgres · Deno Edge Functions · Gemini 2.5 Flash through the Lovable AI Gateway.

<p>
  <a href="https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-">Explore the repository ↗</a>
</p>

<details>
<summary><strong>Follow the implementation · architecture and source files</strong></summary>

```mermaid
flowchart LR
    A[React and TypeScript UI] --> B[Scenario and quiz flow]
    B --> C[Supabase Auth]
    C --> D[Evaluate-answer Edge Function]
    D --> E[AI Gateway]
    E --> F[Structured coaching feedback]
    F --> G[Decision logs in Postgres]
    G --> H[After-action report]
    H --> I[Pattern and confidence insights]
```

**Useful source files**

- [Quiz flow](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/src/pages/Quiz.tsx)
- [After-action report](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/src/pages/AfterActionReport.tsx)
- [Confidence meter](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/src/components/training/ConfidenceMeter.tsx)
- [Decision-pattern insight](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/src/components/training/DecisionPatternInsight.tsx)
- [Authenticated AI feedback function](https://github.com/eeshajeyaraj-bot/Crisis-Coach-Simulator-/blob/main/supabase/functions/evaluate-answer/index.ts)

</details>

---

*Visual note: the project covers are custom illustrations, not product screenshots. The current project repositories do not contain committed application screenshots yet.*

### Appendix · More work and practice

[![More work — portfolio and practice repositories](assets/portfolio-cover.svg)](https://github.com/eeshajeyaraj-bot?tab=repositories)

- [Personal portfolio](https://github.com/eeshajeyaraj-bot/My-Portfolio) — a web portfolio built with HTML, CSS and JavaScript.
- [Python practice](https://github.com/eeshajeyaraj-bot/placements) — a collection of programming exercises and problem-solving practice.
- [All repositories](https://github.com/eeshajeyaraj-bot?tab=repositories)

## III · The reference shelf

*Tools I have used in projects, coursework and hands-on practice.*

| Focus | Technologies |
|:--|:--|
| **Programming languages** | Python · C · JavaScript · TypeScript |
| **Frontend development** | React · HTML · CSS · Tailwind CSS · Vite |
| **Backend & databases** | Supabase · PostgreSQL · SQL · REST APIs · Deno Edge Functions |
| **Data analytics** | Pandas · NumPy · Excel |
| **Tools & delivery** | Git · GitHub · GitHub Actions · VS Code · Vercel |

I’m continuing to strengthen my full-stack foundations, data structures and algorithms, and practical data analysis.

## IV · About the author

Away from the keyboard, you will usually find me reading.

I’m an Information Technology undergraduate who learns best by building, testing and improving real things. I enjoy moving between the user experience and the engineering underneath it: how a feature feels, how its data moves, and what happens when something goes wrong.

My current direction sits at the intersection of **full-stack product development**, **data-informed problem solving** and **useful AI features**. I value clear communication, thoughtful interfaces and steady iteration over technology for its own sake.

## V · Honourable mentions

**Job simulations**

- Deloitte — Data Analytics Job Simulation
- BCG — Data Science Job Simulation

**Hackathon and competition work**

- Smart India Hackathon — KernelSense, a finalist project exploring acoustic monitoring for stored-grain insect detection.
- NIDAR VEGAPilot — confidence-aware navigation concept development.

**Professional interests**

Full-stack applications · Data analytics · AI-assisted workflows · Human-centred product design · Reliable software systems

## VI · Write to me

I’m open to internship opportunities, collaborative projects and conversations with people building useful technology.

- **LinkedIn:** [Eesha Bharathy](https://www.linkedin.com/in/eesha-bharathy-j-79818832b)
- **Email:** [eeshajeyaraj@gmail.com](mailto:eeshajeyaraj@gmail.com)
- **GitHub:** [@eeshajeyaraj-bot](https://github.com/eeshajeyaraj-bot)

---

<p align="center"><sub><em>To be continued…</em></sub></p>
<p align="center"><sub>EB. &nbsp; / &nbsp; 2026</sub></p>
