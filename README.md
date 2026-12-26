<h1 align="center">
  <img src="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/profile-header.svg" width="100%" alt="Akash Salan · Full-stack engineering and applied ML">
</h1>

I'm a **Full Stack Engineer Intern at VALSEA** and a computer science student at the **Central University of Jammu** (B.Tech, 2028). I work on live translation tools, from the REST endpoints that handle speech to the controls people use during a conversation.

[LinkedIn](https://www.linkedin.com/in/akashsalan) · [Projects](#featured-projects) · [Merged pull requests](#merged-pull-requests) · [Experience](#experience)

## Featured projects

### [SustainRoute AI](https://github.com/akashsalan/SustainRouteAI) · Next.js, TypeScript, FastAPI

I built a trip planner that compares ways to travel across Bengaluru. For a trip from Indiranagar to MG Road, switching from Eco to Budget gives cost more weight and recalculates the ranking.

<img src="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/sustainroute-weights.svg" width="100%" alt="For sustainability, cost, time and convenience, Eco uses weights of 65%, 15%, 10% and 10%. Budget uses 20%, 55%, 15% and 10%.">

Python scores each option. The language model explains the result. If the model is offline, a template takes over and the ranking stays the same.

[Trip form](https://github.com/akashsalan/SustainRouteAI/blob/main/frontend/app/transport/page.tsx) → [TypeScript client](https://github.com/akashsalan/SustainRouteAI/blob/main/frontend/lib/api.ts) → [FastAPI endpoint](https://github.com/akashsalan/SustainRouteAI/blob/main/backend/api/routes_transport.py) → [Scoring logic](https://github.com/akashsalan/SustainRouteAI/blob/main/backend/engines/optimization_engine.py)

### [iTantra](https://github.com/akashsalan/itantra-offline-voice) · Kotlin, Jetpack Compose, ONNX, Protobuf

For Smart India Hackathon, my team and I built an offline voice messenger for **10 languages**. To keep messages small, the sending phone transcribes speech locally. Only the text and message details travel over Wi-Fi or Bluetooth.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/itantra-message-still.png">
  <img src="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/itantra-message.svg" width="100%" alt="iTantra message flow. The sender transcribes speech, a local connection carries the text, and the receiver synthesizes speech.">
</picture>

On a Moto G34 5G, I measured **3.43 seconds** from the end of speech to the end of playback on the other phone.

[Two-phone demo](https://github.com/akashsalan/itantra-offline-voice#try-it-on-two-phones) · [Device measurements](https://github.com/akashsalan/itantra-offline-voice#measured-on-a-phone) · [Protocol tests](https://github.com/akashsalan/itantra-offline-voice/blob/main/app/src/androidTest/java/org/itantra/app/ProtocolSessionTest.kt)

## Merged pull requests

- **[Project N.O.M.A.D. #954](https://github.com/Crosstalk-Solutions/project-nomad/pull/954)** · A blocked network check disabled installs and updates even when downloads worked. I changed the check to try several endpoints in parallel and accept the first response.
- **[Viap #28](https://github.com/Chunyu33/viap/pull/28)** · I made the Windows app remember the language chosen during installation. Users can switch between English and Simplified Chinese in Settings.

## Experience

**Full Stack Engineer Intern · VALSEA**<br>
Singapore, remote · July 2026–present<br>
💻 [Work GitHub — @akashvalsea](https://github.com/akashvalsea)

- Maintain **15+ REST endpoints** for speech and translation, including request routing and input validation.
- Added automatic language detection to the transcription playground by connecting a new toggle to the existing speech pipeline. Updated the API documentation.
- Co-developed the dashboard administrators use to review and approve registrations.
- Wrote JavaScript load tests for four endpoints using k6. Built Grafana dashboards for development and production.
- Migrated three speech and translation apps from Railway to Google Cloud.

<details>
<summary><strong>More projects and technical experience</strong></summary>

**Retinal A-eye** · I built a React and TypeScript interface for reviewing retinal images. A FastAPI service validates uploads, generates a heatmap showing which regions influenced the prediction, and creates a PDF report. Results are stored in PostgreSQL through Supabase.

**[Asli Fasal](https://github.com/akashsalan/AI-Crop-Recommendation)** · A JavaScript form sends soil, rainfall and sowing data to a Python API that ranks crops and explains the top three choices.

| Previous role | Contribution |
| --- | --- |
| **Software Engineering Intern · TechX**<br>Feb–Apr 2026 | Improved the reliability of AIArchives conversation ingestion across three Python modules. |
| **AI/ML Intern · HEProAI**<br>Jan–Mar 2026 | Built preprocessing pipelines for 5,000+ student records. Three scoring models cut manual review time by 40%. |
| **Cybersecurity Intern · CDAC**<br>Apr–Jun 2025 | Performed vulnerability assessments and security testing in isolated environments. |
| **AI Intern · Edunet Foundation (Microsoft & AICTE)**<br>Apr–May 2025 | Trained and evaluated supervised learning models with scikit-learn on a dataset of 10,000+ records. |

</details>

<details>
<summary><strong>GitHub activity</strong></summary>

<!-- github-contributions:start -->

| Public pull requests | GitHub contribution calendar |
| --- | --- |
| [**2** merged](https://github.com/search?q=is%3Apublic+is%3Apr+author%3Aakashsalan+is%3Amerged&type=pullrequests) | **166** contributions in the last 365 days |
| [**2** merged outside my repositories](https://github.com/search?q=is%3Apublic+is%3Apr+author%3Aakashsalan+is%3Amerged+-user%3Aakashsalan&type=pullrequests) | **0 days** current streak · **4 days** longest streak |
| [**0** open](https://github.com/search?q=is%3Apublic+is%3Apr+author%3Aakashsalan+is%3Aopen&type=pullrequests) | **35** active days in the last 365 days |

<sub>Updated 26 Dec 2026 (India time). Streaks count consecutive days with activity on my [public contribution calendar](https://github.com/akashsalan?tab=overview). Longest streak covers my account history.</sub>

<!-- github-contributions:end -->

</details>
