<!--
EB. project README template.
Replace every {{placeholder}}. Delete any section you cannot back up with the code.
Generate the banner with: python brand/make_assets.py banner --out docs/brand/banner.svg ...
-->

<img src="docs/brand/banner.svg" alt="{{Project name}} — {{one-line description}}" width="100%">

**{{One sentence: the problem this solves and for whom.}}**

<p>
  <a href="{{live-demo-url}}"><strong>Live demo ↗</strong></a> &nbsp;·&nbsp;
  <a href="#getting-started"><strong>Run it locally</strong></a> &nbsp;·&nbsp;
  <a href="#how-it-works"><strong>How it works</strong></a>
</p>

## Why it exists

{{Two or three sentences on the problem and the idea.}}

## What it does

- **{{Feature}}** — {{what a user can do}}
- **{{Feature}}** — {{what a user can do}}
- **{{Feature}}** — {{what a user can do}}

## Preview

<!-- Add only real screenshots from the running app: docs/screenshots/*.png -->

## How it works

```mermaid
flowchart LR
    A[{{Client}}] --> B[{{Service}}]
    B --> C[({{Database}})]
```

| Look at | To see |
|:--|:--|
| [`{{path}}`]({{path}}) | {{what it shows}} |

## Built with

| Layer | Technologies |
|:--|:--|
| Frontend | {{…}} |
| Backend | {{…}} |
| Data | {{…}} |
| Tooling | {{…}} |

## Getting started

```bash
git clone {{repo-url}}
cd {{repo-name}}
npm install
cp .env.example .env   # then add your own values
npm run dev
```

## Security

{{Never commit `.env` files or keys. Describe how secrets are handled.}}

## Roadmap

- [ ] {{Next step}}

---

<sub>Part of the <a href="https://github.com/eeshajeyaraj-bot">EB.</a> project portfolio.</sub>
