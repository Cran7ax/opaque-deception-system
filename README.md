<div align="center">

# Opaque

An active cyber deception console that hands attackers fake assets, wastes their time in a tarpit, and streams everything to a live dashboard.

`Python` · `React` · `Vite` · `Cyber Deception`

</div>

---

Most security tools stop at blocking traffic. Opaque plays with a different idea: give an attacker something believable to touch, drag them into a controlled tarpit, and turn their own actions into telemetry.

It bundles decoy assets, a Python tarpit backend, a safe mock stealer to simulate attacks locally, and a React dashboard to watch sessions unfold in real time. Built for security research, demos, and testing how deception holds up in practice.

### What it does

- **Decoy assets:** Fake credentials and files stored under `decoys/` to pull attention away from real resources.
- **Tarpit engine:** `tarpit_server.py` keeps simulated sessions busy with fabricated responses while recording every interaction.
- **Safe attack simulation:** `mock_stealer.py` walks through recon, decoy discovery, credential grabs, and simulated exfiltration locally—no real credentials or external targets involved.
- **Incident console:** A React dashboard tracking active sessions, kill-chain timelines, touched decoys, estimated time wasted, and a simulated deception score.

### Run it locally

Requires Node.js, npm, and Python 3.

```bash
git clone [https://github.com/Cran7ax/opaque-deception-system.git](https://github.com/Cran7ax/opaque-deception-system.git)
cd opaque-deception-system

npm install
npm run dev
```

In two separate terminals, spin up the tarpit backend and the simulated attacker:

```bash
python tarpit_server.py
```

```bash
python mock_stealer.py
```

<details>
<summary><strong>Files, tracked metrics & scope</strong></summary>

```text
opaque-deception-system/
├── decoys/             # fake credentials & deception files
├── tarpit_server.py    # tarpit backend & event logger
├── mock_stealer.py     # safe local attacker simulator
├── App.jsx             # React incident response dashboard
├── main.jsx            # React entry point
├── index.html          # app shell
└── vite.config.js      # Vite config
```

| Metric | What it tracks |
|---|---|
| Fake Credentials | Decoy credentials touched during a session |
| Attack Sessions | Active simulated sessions |
| Generated Data | Fabricated payload volume served inside the tarpit |
| Attacker Time | Estimated time spent interacting with decoys |
| Deception Score | Simulated score for deception effectiveness |
| Kill Chain Timeline | Ordered sequence of observed attack events |

*Note: Built strictly for controlled education, research, and local demos. All telemetry is simulated—don't point deception or attack tooling at systems you don't own or have permission to test.*

</details>

### Still on the list

- Persistent event storage and Docker deployment
- Multi-session dashboard views and a bigger decoy library
- Threat intel hooks and sharper deception scoring 👀

---

<div align="center">
  <sub>Built by Dev Parmar · Turning attacker curiosity into telemetry (and wasting their time on purpose 🥀)</sub>
</div>
