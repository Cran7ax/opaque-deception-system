<div align="center">

# 🛡️ Opaque

### Active Deception & Incident Response Console

**Detect. Observe. Distract.**

A cybersecurity research and educational platform that uses **deception assets, simulated attack activity, and real-time visualization** to demonstrate how defenders can detect and study malicious behavior.

<br>

[![Python](https://img.shields.io/badge/Python-111111?style=flat-square\&logo=python\&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-111111?style=flat-square\&logo=react\&logoColor=white)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-111111?style=flat-square\&logo=vite\&logoColor=white)](https://vite.dev/)
[![Cybersecurity](https://img.shields.io/badge/Cybersecurity-111111?style=flat-square\&logo=hackthebox\&logoColor=white)](https://github.com/Cran7ax/opaque-deception-system)
[![License](https://img.shields.io/badge/License-MIT-111111?style=flat-square)](#license)

</div>

---

## Overview

Traditional security systems often focus on **blocking or detecting** an attacker.

Opaque explores another approach:

> **Give the attacker something believable to interact with, observe what happens, and make the interaction costly and time-consuming.**

Opaque creates a controlled environment containing **decoy credentials, fake assets, simulated attacker activity, and a monitoring dashboard**.

The project is designed for cybersecurity education, experimentation, and hackathon demonstrations.

---

## How It Works

```text
                    ┌─────────────────────┐
                    │   Simulated Attacker │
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
                    │ Observe & Distract  │
                    └──────────┬──────────┘
                               │
                    ┌──────────┴──────────┐
                    ▼                     ▼
          ┌─────────────────┐   ┌─────────────────┐
          │ Attack Events   │   │ Session Metrics │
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
* Live activity timeline
* Active session tracking
* Session summaries
* Security event metrics

### 🕸️ Tarpit Engine

The tarpit component creates a controlled environment designed to keep simulated attacker activity engaged with **fake assets** rather than real resources.

It can be used to demonstrate:

* Fake credentials
* Decoy files
* Simulated attacker workflows
* Interaction tracking
* Attacker time-wasting techniques

### 📊 Security Dashboard

The frontend provides a centralized view of simulated attack activity, including:

* Active sessions
* Attack events
* Deception activity
* Timeline visualization
* Session statistics
* Security metrics

---

## Project Architecture

```text
opaque-deception-system/
│
├── decoys/
│   └── Fake / simulated deception assets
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
│   └── Deception / tarpit backend
│
├── index.html
│
├── package.json
│
├── vite.config.js
│
└── README.md
```

---

## Attack Simulation

Opaque includes a **safe mock attacker** for demonstration purposes.

The simulated workflow can represent a simplified attack path:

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

Opaque is designed around the idea that deception can provide defenders with additional telemetry about an interaction.

Example metrics include:

| Metric                  | Purpose                                          |
| ----------------------- | ------------------------------------------------ |
| **Fake Credentials**    | Number of decoy credentials interacted with      |
| **Attack Sessions**     | Currently tracked simulated sessions             |
| **Generated Data**      | Data generated inside the controlled environment |
| **Attacker Time**       | Estimated time spent interacting with decoys     |
| **Deception Score**     | Overall simulated deception effectiveness        |
| **Kill Chain Timeline** | Sequence of observed attack events               |

> Metrics are intended for controlled demonstrations and should not be interpreted as production-grade security measurements.

---

## Tech Stack

### Frontend

* React
* Vite
* JavaScript

### Backend / Simulation

* Python
* Tarpit engine
* Mock attack simulation

### Security Concepts

* Cyber deception
* Decoy assets
* Tarpits
* Incident monitoring
* Attack telemetry
* Controlled attack simulation

---

## Getting Started

### Requirements

Make sure you have:

* Node.js
* npm
* Python 3.x
* Git

### Clone

```bash
git clone https://github.com/Cran7ax/opaque-deception-system.git
cd opaque-deception-system
```

### Install frontend dependencies

```bash
npm install
```

### Start the frontend

```bash
npm run dev
```

### Start the simulation backend

In another terminal:

```bash
python tarpit_server.py
```

### Run the mock attacker

```bash
python mock_stealer.py
```

> The exact execution flow may change as the project evolves.

---

## Screenshots

> Screenshots and demonstrations will be added as the dashboard evolves.

Recommended showcase captures:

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

Opaque is intended strictly for:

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

## License

This project is licensed under the **MIT License**.

---

<div align="center">

**Opaque**

*Turning attacker attention into defensive telemetry.*

<br>

Built by **[Dev Parmar](https://github.com/Cran7ax)**

[GitHub](https://github.com/Cran7ax) · [Portfolio](https://devparmar.vercel.app)

</div>
