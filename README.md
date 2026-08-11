<div align="center">

# 🛡️ Opaque

### Active Deception & Incident Response Console

**Detect. Observe. Distract.**

A cybersecurity research and educational platform using **deception assets, simulated attack activity, and real-time visualization** to demonstrate how defenders can detect, observe, and study malicious behavior.

<br>

[![Python](https://img.shields.io/badge/Python-111111?style=flat-square\&logo=python\&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-111111?style=flat-square\&logo=react\&logoColor=white)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-111111?style=flat-square\&logo=vite\&logoColor=white)](https://vite.dev/)
[![Cybersecurity](https://img.shields.io/badge/Cybersecurity-111111?style=flat-square\&logo=hackthebox\&logoColor=white)](https://github.com/Cran7ax/opaque-deception-system)

</div>

---

## Overview

Traditional security systems focus heavily on **blocking and detecting** attackers.

Opaque explores a different defensive approach:

> **Give an attacker something believable to interact with, observe the interaction, and turn that activity into useful defensive telemetry.**

Opaque creates a controlled environment containing **decoy credentials, fake assets, simulated attacker activity, and a monitoring dashboard**.

The project is built for cybersecurity education, experimentation, research, and hackathon demonstrations.

---

## How It Works

```text
                    ┌─────────────────────┐
                    │   Simulated Attacker│
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Decoy Assets    │
                    │ Credentials / Files │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    Tarpit Engine    │
                    │  Observe & Distract │
                    └──────────┬──────────┘
                               │
                    ┌──────────┴──────────┐
                    ▼                     ▼
          ┌─────────────────┐   ┌─────────────────┐
          │  Attack Events  │   │ Session Metrics │
          └────────┬────────┘   └────────┬────────┘
                   │                     │
                   └──────────┬──────────┘
                              ▼
                    ┌─────────────────────┐
                    │   Opaque Dashboard  │
                    │                     │
                    │ Events • Sessions   │
                    │ Metrics • Timeline  │
                    └─────────────────────┘
```

---

## Core Features

### 🎭 Active Deception

* Decoy credentials and assets
* Simulated attacker interactions
* Controlled fake environments
* Attacker session tracking
* Deception-oriented monitoring

### 📡 Incident Monitoring

* Attack event visualization
* Activity timeline
* Active session tracking
* Session summaries
* Security event metrics

### 🕸️ Tarpit Engine

The tarpit component creates a controlled environment designed to keep simulated attacker activity engaged with **fake assets** rather than real resources.

It demonstrates:

* Fake credentials
* Decoy files
* Simulated attacker workflows
* Interaction tracking
* Attacker time-wasting techniques

### 📊 Security Dashboard

The React dashboard provides a centralized view of simulated activity, including:

* Active sessions
* Attack events
* Deception activity
* Timeline visualization
* Session statistics
* Security metrics

---

## Architecture

```text
opaque-deception-system/
│
├── decoys/
│   └── Simulated deception assets
│
├── App.jsx
│   └── Dashboard interface
│
├── main.jsx
│   └── React entry point
│
├── mock_stealer.py
│   └── Safe simulated attacker
│
├── tarpit_server.py
│   └── Tarpit / deception backend
│
├── index.html
├── package.json
├── vite.config.js
└── README.md
```

---

## Attack Simulation

Opaque includes a **safe mock attacker** for controlled demonstrations.

The simulated workflow follows a simplified attack path:

```text
Reconnaissance
      │
      ▼
Decoy Discovery
      │
      ▼
Credential Interaction
      │
      ▼
Simulated Exfiltration
      │
      ▼
Tarpit Engagement
      │
      ▼
Activity Recorded
      │
      ▼
Dashboard Visualization
```

No real credentials or real-world targets are required.

---

## Security Metrics

Opaque explores how deception can generate additional telemetry during an interaction.

| Metric                  | Purpose                                          |
| ----------------------- | ------------------------------------------------ |
| **Fake Credentials**    | Decoy credentials interacted with                |
| **Attack Sessions**     | Currently tracked simulated sessions             |
| **Generated Data**      | Data generated inside the controlled environment |
| **Attacker Time**       | Estimated time spent interacting with decoys     |
| **Deception Score**     | Simulated measure of deception effectiveness     |
| **Kill Chain Timeline** | Sequence of observed attack events               |

> These metrics are intended for controlled demonstrations and should not be interpreted as production-grade security measurements.

---

## Tech Stack

### Frontend

`React` · `Vite` · `JavaScript`

### Backend & Simulation

`Python` · `Tarpit Engine` · `Mock Attack Simulation`

### Security Concepts

`Cyber Deception` · `Decoy Assets` · `Tarpits` · `Incident Monitoring` · `Attack Telemetry`

---

## Getting Started

### Requirements

* Node.js
* npm
* Python 3.x
* Git

### Clone

```bash
git clone https://github.com/Cran7ax/opaque-deception-system.git
cd opaque-deception-system
```

### Install dependencies

```bash
npm install
```

### Start the frontend

```bash
npm run dev
```

### Start the backend

In another terminal:

```bash
python tarpit_server.py
```

### Run the mock attacker

```bash
python mock_stealer.py
```

> The execution flow may change as the project evolves.

---

## Screenshots

Screenshots and demonstrations will be added as the dashboard evolves.

Recommended captures:

* Dashboard overview
* Active attack session
* Deception metrics
* Attack timeline
* Decoy interaction
* Tarpit activity

---

## Roadmap

### Completed

* [x] Interactive deception dashboard
* [x] Decoy asset system
* [x] Mock attacker simulation
* [x] Tarpit simulation
* [x] Attack activity visualization
* [x] Session monitoring

### Planned

* [ ] Threat intelligence integration
* [ ] Advanced attack analytics
* [ ] Improved deception scoring
* [ ] Multi-session visualization
* [ ] Persistent event storage
* [ ] Docker deployment
* [ ] Improved incident investigation workflow
* [ ] Expanded decoy asset library

---

## Why Opaque?

The goal isn't to build another antivirus.

Opaque explores a different defensive philosophy:

```text
Don't just block the attacker.

Give them something to interact with.

Observe the interaction.

Waste their time.

Learn from the behavior.
```

---

## ⚠️ Responsible Use

Opaque is intended for:

* Cybersecurity education
* Defensive security research
* Controlled demonstrations
* Hackathons
* Security experimentation

The project uses **simulated attackers, fake credentials, and controlled decoy assets**.

Do not use the software against systems, accounts, networks, or data that you do not own or have explicit authorization to test.

---

## Contributing

Contributions, ideas, and improvements are welcome.

If you find a bug or have an idea for improving the deception model, feel free to open an issue or submit a pull request.

---

<div align="center">

### Opaque

*Turning attacker attention into defensive telemetry.*

Built by **[Dev Parmar](https://github.com/Cran7ax)**

[GitHub](https://github.com/Cran7ax) · [Portfolio](https://devparmar.vercel.app)

</div>
