<h1 align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/profile-header-still.png">
    <img src="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/profile-header.svg" width="100%" alt="Akash Salan · Backend engineering and applied machine learning">
  </picture>
</h1>

I'm a **Full Stack Engineer Intern at VALSEA** and a computer science engineering student at the **Central University of Jammu**. At VALSEA, I build APIs for live, two-way translation. My own projects take speech recognition onto Android phones and make retinal image classifications easier to inspect.

[LinkedIn](https://www.linkedin.com/in/akashsalan) · [Contributions](#github-contributions) · [Projects](#featured-projects) · [Experience](#experience) · [Technical skills](#technical-skills) · [Education](#education)

## GitHub contributions

**Merged into Project N.O.M.A.D.** I fixed a connectivity check that disabled installs and updates when a network blocked the primary probe. The app now checks multiple endpoints in parallel and stays usable when any of them responds. [View merged PR #954](https://github.com/Crosstalk-Solutions/project-nomad/pull/954)

<!-- github-contributions:start -->

| Public pull requests | GitHub contribution calendar |
| --- | --- |
| [**4** merged](https://github.com/search?q=is%3Apublic+is%3Apr+author%3Aakashsalan+is%3Amerged&type=pullrequests) | **172** contributions in the last 365 days |
| [**1** merged outside my repositories](https://github.com/search?q=is%3Apublic+is%3Apr+author%3Aakashsalan+is%3Amerged+-user%3Aakashsalan&type=pullrequests) | **2 days** current streak · **4 days** longest streak |
| [**1** open](https://github.com/search?q=is%3Apublic+is%3Apr+author%3Aakashsalan+is%3Aopen&type=pullrequests) · [viap #28](https://github.com/Chunyu33/viap/pull/28) | **34** active days in the last 365 days |

<sub>Updated 29 Nov 2026 (India time). Streaks count consecutive days with activity on my [public contribution calendar](https://github.com/akashsalan?tab=overview). Longest streak covers my account history.</sub>

<!-- github-contributions:end -->

## Featured projects

### iTantra · Offline voice messaging

Two nearby Android phones can exchange spoken messages in **10 languages** without an internet connection. The sender transcribes speech locally and sends a compact Protobuf message over Wi-Fi Direct, local Wi-Fi, or Bluetooth. The receiving phone reads the transcript aloud.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/itantra-message-still.png">
  <img src="https://raw.githubusercontent.com/akashsalan/akashsalan/main/assets/itantra-message.svg" width="100%" alt="iTantra message flow. The sender transcribes speech, a local connection carries the text, and the receiver synthesizes speech.">
</picture>

On a **Moto G34 5G**, transcription took **0.13 seconds per second of speech**. From the moment the speaker stopped to the end of playback on the receiving phone, the measured time was **3.43 seconds**.

Built with Kotlin, Jetpack Compose, ONNX, and Protobuf for Smart India Hackathon 2026 (PS 26173). [Explore iTantra](https://github.com/akashsalan/itantra-offline-voice)

### Retinal A-eye · Explainable image classification

I trained an EfficientNet-B0 model to classify four retinal conditions. The pipeline checks the input image before classification. A Grad-CAM implementation I wrote highlights which image regions influenced the prediction. A React and TypeScript interface connects to a FastAPI backend that generates PDF reports and stores results in Supabase.

<details>
<summary><strong>More public projects</strong></summary>

- **Phantom-OS** brings screen text recognition and live audio transcription into a keyboard-driven Windows overlay built with C# and WPF. [Repository](https://github.com/akashsalan/phantom-os)
- **Asli Fasal** ranks crops using soil conditions, rainfall, and sowing month, then suggests a fertilizer plan through a FastAPI service. [Repository](https://github.com/akashsalan/AI-Crop-Recommendation)
- **Career Recommender API** uses a decision tree to suggest career paths from a student's academic stream, strongest subject, and interests. [Repository](https://github.com/akashsalan/career-recommender)

</details>

## Experience

**Full Stack Engineer Intern · VALSEA Pte. Ltd.**<br>
July 2026–present · Singapore, remote

- Build and maintain **15+ REST APIs**, including routing and validation for a live translation application.
- Cut **p95 API latency by 35%** after testing with **500+ virtual users** in k6 and fixing bottlenecks. Built Grafana dashboards using AWS CloudWatch metrics.
- Migrated **three backend services** from Railway to Google Cloud, containerized them with Docker, and deployed them on Kubernetes.
- Led a backend security audit and fixed **10+ issues** across validation, rate limiting, secrets handling, and access controls.

| Previous role | Contribution |
| --- | --- |
| **Software Engineering Intern · TechX**<br>Feb–Apr 2026 | Improved the reliability of AIArchives conversation ingestion across three Python modules. |
| **AI/ML Intern · HEProAI**<br>Jan–Mar 2026 | Built preprocessing pipelines for 5,000+ student records. Three scoring models cut manual review time by 40%. |
| **Cybersecurity Intern · CDAC**<br>Apr–Jun 2025 | Performed vulnerability assessments and security testing in isolated environments. |
| **AI Intern · Edunet Foundation (Microsoft & AICTE)**<br>Apr–May 2025 | Trained and evaluated supervised learning models with scikit-learn on a dataset of 10,000+ records. |

## Technical skills

| Area | Tools I work with |
| --- | --- |
| Languages | Python, TypeScript, JavaScript, Kotlin, C++, Java, SQL |
| Backend & data | FastAPI, Flask, Node.js, Pydantic, PostgreSQL, Supabase |
| Infrastructure & performance | Docker, Kubernetes, Google Cloud, AWS CloudWatch, Grafana, k6, Linux |
| Machine learning & vision | PyTorch, ONNX, scikit-learn, OpenCV, pandas, NumPy |
| Web & Android | React, Next.js, Tailwind CSS, Jetpack Compose |

## Education

**B.Tech in Computer Science Engineering · Central University of Jammu**<br>
July 2024–present · Jammu, India

Coursework includes data structures and algorithms, software engineering, cloud computing, artificial intelligence, and machine learning.
