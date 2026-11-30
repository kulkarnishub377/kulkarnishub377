<!-- Profile README for github.com/kulkarnishub377/kulkarnishub377 -->

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=230&color=0:03045e,50:0077b6,100:00b4d8&text=Shubham%20Kulkarni&fontColor=ffffff&fontSize=58&fontAlignY=36&desc=AI%20%2F%20ML%20Engineer%20%C2%B7%20Computer%20Vision%20%C2%B7%20Edge%20AI%20%C2%B7%20GenAI&descSize=19&descAlignY=58&animation=fadeIn" width="100%" alt="Shubham Kulkarni banner"/>

<a href="https://shubhamkulkarni.me">
<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=3200&pause=900&color=00B4D8&center=true&vCenter=true&width=760&lines=50%2C000%2B+vehicles+read+every+day+on+Indian+highways;12+cameras+on+ONE+GPU+with+every+detector+on;150K%2B+forensic+re-ID+queries+a+day+under+100+ms;AIR+1+%E2%80%94+Smart+India+Hackathon+2023;From+models+to+production.+End+to+end." alt="Typing animation"/>
</a>

<br/>

<a href="https://shubhamkulkarni.me"><img src="https://img.shields.io/badge/Portfolio-shubhamkulkarni.me-00B4D8?style=for-the-badge&logo=googlechrome&logoColor=white"/></a>
<a href="https://www.linkedin.com/in/shubhkulk21/"><img src="https://img.shields.io/badge/LinkedIn-shubhkulk21-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="mailto:21shubhamkulkarni@gmail.com"><img src="https://img.shields.io/badge/Email-Say%20hello-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
<a href="https://shubhamkulkarni.me/Asset/Shubham_Kulkarni_Resume.pdf"><img src="https://img.shields.io/badge/R%C3%A9sum%C3%A9-PDF-2b9348?style=for-the-badge&logo=adobeacrobatreader&logoColor=white"/></a>

<br/>

<img src="https://img.shields.io/badge/Open%20to-AI%2FML%20%26%20Computer%20Vision%20roles-brightgreen?style=flat-square"/>
<img src="https://img.shields.io/badge/Based%20in-Pune%2C%20India-orange?style=flat-square&logo=googlemaps&logoColor=white"/>
<img src="https://komarev.com/ghpvc/?username=kulkarnishub377&label=Profile%20views&style=flat-square&color=023e8a"/>
<img src="https://img.shields.io/github/followers/kulkarnishub377?style=flat-square&logo=github&color=181717"/>

</div>

---

## 👋 About me

I'm an **AI/ML Engineer at Arya Omnitalk (Arvind Group), Pune**, building production **computer vision and edge AI for Indian national highways**. I own systems end to end: model development, TensorRT optimisation, real-time inference, backend services, dashboards and deployment on NVIDIA Jetson and GPU servers. I also build RAG and agent applications on the side.

<table>
<tr>
<td width="50%" valign="top">

```text
🔭  Working on   VIDS · TMCS · vehicle re-ID
⚡  Specialty    real-time CV on edge hardware
🧠  Exploring    LangGraph agents · Google ADK
🌱  Learning     inference scheduling at scale
🏆  Proud of     AIR 1, Smart India Hackathon '23
📝  Writing      shubhamkulkarni.me/blog
```

</td>
<td width="50%" valign="top">

```text
language   Python
models     YOLO · RT-DETR · OSNet
tracking   ByteTrack · Kalman
inference  TensorRT FP16 · ONNX · CUDA
edge       Jetson Orin Nano / NX
serve      FastAPI · SSE · Socket.IO
```

</td>
</tr>
</table>

---

## 📈 Impact in numbers

<div align="center">

| 🚗 **50K+** | 🎥 **12 cams / 1 GPU** | ⚡ **126 ms** | 🔍 **150K+/day** | 🧪 **2,400+** |
|:---:|:---:|:---:|:---:|:---:|
| unique vehicles a day on a ~100 km corridor | every detector on, one RTX 5060 Ti | median detect-and-track on Jetson Orin Nano | forensic re-ID queries, <100 ms each | automated tests across VIDS and TMCS |

| 🎯 **90%+** | 🚨 **<150 ms** | 📡 **26 streams** | 🚀 **30×** | 📊 **141K clicks** |
|:---:|:---:|:---:|:---:|:---:|
| ANPR accuracy in production | operator alert latency | on one GPU server (TMCS) | faster retrieval with FAISS IVF | in 3 months, MHADA Pune Explorer |

</div>

---

## 🏗️ What I build: the VIDS pipeline

```mermaid
flowchart LR
    A[📹 RTSP cameras] --> B[GPU decode]
    B --> C[YOLO · TensorRT FP16]
    C --> D[ByteTrack]
    D --> E[ANPR<br/>plate det + PP-OCRv4]
    D --> F[Violation &<br/>incident engines]
    E --> G[(PostgreSQL)]
    F --> G
    G --> H[🖥️ Live dashboard<br/>SSE / Socket.IO]
    G --> I[🔗 ATMS sync]
    style A fill:#0077b6,color:#fff,stroke:none
    style C fill:#00b4d8,color:#03045e,stroke:none
    style G fill:#03045e,color:#fff,stroke:none
    style H fill:#2b9348,color:#fff,stroke:none
```

> Scaled from one Jetson Orin Nano to **12 cameras on one RTX GPU** by replacing per-camera RT-DETR engines with a shared engine pool and removing a GPU lock that consumed ~90% of frame time. [Read the story →](https://shubhamkulkarni.me/blog/vids-12-cameras-one-gpu.html)

---

## 🛠️ Tech stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,opencv,fastapi,django,flask,docker,kubernetes,postgres,redis,linux,git,gcp,aws,azure,githubactions,nextjs,ts,js&perline=10" alt="Tech icons"/>

</div>

| Area | Tools |
|---|---|
| 👁️ **Computer Vision** | `YOLOv5/v8/11` · `RT-DETR` · `ByteTrack` · `Kalman` · `OSNet / ResNet re-ID` · `PaddleOCR` · `OpenCV` · `ANPR` |
| ⚙️ **Inference & Edge** | `TensorRT FP16` · `ONNX Runtime` · `CUDA` · `NVIDIA Jetson` · `GStreamer` · `RTSP / ONVIF` · `MediaMTX` |
| 🤖 **GenAI & Agents** | `RAG` · `LangChain` · `LangGraph` · `Google ADK` · `FAISS` · `Qdrant` · `BM25 + RRF` · `Ollama` · `Gemini` |
| 🧩 **Backend & Data** | `FastAPI` · `Django / DRF` · `Flask` · `asyncio` · `WebSockets` · `PostgreSQL` · `Redis` · `SQLite` |
| 🚢 **MLOps & Cloud** | `Docker` · `systemd` · `CI/CD` · `pytest` · `GCP / Vertex AI` · `AWS` · `Azure` |

---

## 🚀 Featured projects

### 🏢 Production work (Arya Omnitalk, proprietary)

<table>
<tr>
<td width="50%" valign="top">

#### 🛣️ [VIDS — Edge AI Highway Enforcement](https://shubhamkulkarni.me/work/vides.html)
Records **every** passing vehicle, plus **16 violation and incident types** (helmet, triple riding, seatbelt, speed, wrong-way, lane rules).
**50K+ vehicles/day · 90%+ ANPR · 7 models per node**

`TensorRT` `YOLO` `ByteTrack` `PaddleOCR` `FastAPI` `PostgreSQL`

</td>
<td width="50%" valign="top">

#### 🚨 [TMCS — Highway Incident Detection](https://shubhamkulkarni.me/work/tmcs.html)
NHAI ATMS-aligned incident detection on **existing PTZ cameras**. Night-glare filtering, PTZ-aware zones, write-once SHA-256 evidence.
**26 streams on one GPU · 7 incident rules**

`YOLO` `RT-DETR` `Tracking` `Docker`

</td>
</tr>
<tr>
<td colspan="2" valign="top">

#### 🔎 [Vehicle Re-Identification & Forensic Search](https://shubhamkulkarni.me/blog/vehicle-re-identification.html)
OSNet + ResNet embeddings with FAISS IVF for cross-camera vehicle search. **150K+ queries/day · under 100 ms · 30× faster retrieval.**

</td>
</tr>
</table>

### 🌐 Personal and open source

<table>
<tr>
<td width="33%" valign="top">

**🏠 [MHADA Pune Explorer](https://mhadaexplore.app)**
English/Marathi guide to the MHADA housing lottery. Search over 2.68 lakh applications, EMI calculator, Cloudflare Workers.
**141K clicks · 1.56M impressions**

</td>
<td width="33%" valign="top">

**🏷️ [Data Annotation Studio](https://github.com/kulkarnishub377/Data_Annotation_Tool)**
Offline labelling with YOLO auto-labelling, dataset health report, YOLO/COCO export.
**100K images in 30 min on Jetson Orin NX**

</td>
<td width="33%" valign="top">

**📄 [DocuAI Studio](https://github.com/kulkarnishub377/Document-AI---RAG-Pipeline)**
Local RAG with FAISS + BM25 + RRF, reranking, OCR, knowledge graph, cited answers.
**48 API endpoints · Mistral via Ollama**

</td>
</tr>
<tr>
<td valign="top">

**🤖 [OmniSight](https://github.com/kulkarnishub377/OmniSight)**
Multi-modal incident platform: IoT, camera and audio signals, an investigating agent and Qdrant memory.

</td>
<td valign="top">

**🏙️ [CivicMind](https://github.com/kulkarnishub377/CivicMind)**
Decision support for city teams with Gemini agents, forecasting and a RAG assistant on Google Cloud.

</td>
<td valign="top">

**🌱 [JalTantra](https://shubhamkulkarni.me/JalTantra/)**
IoT + ML smart irrigation and crop-disease detection.
🥈 **University Rank 2, SPPU Startup Olympiad 2025**

</td>
</tr>
<tr>
<td valign="top">

**⌨️ [KeyFlow AI](https://github.com/kulkarnishub377/keyflow-ai-typing)**
Offline typing coach, 10 rule-based agents, ~18 MB Windows app.

</td>
<td valign="top">

**🎓 [Alumni Portal](https://github.com/kulkarnishub377/Alumni_Management_portal)**
Django/DRF platform adopted by the college. 19 models, 50+ REST APIs, 4 dashboards.

</td>
<td valign="top">

**♻️ [E-Zero](https://shubhamkulkarni.me/e_waste/)**
AI e-waste management system.
🥇 **AIR 1, Smart India Hackathon 2023**

</td>
</tr>
</table>

---

## 💼 Experience

```text
 Aug 2025 ─ now   Software Engineer, AI/ML · Arya Omnitalk Wireless (Arvind Group), Pune
                  VIDS · TMCS · vehicle re-identification · 2,400+ tests
 Oct ─ Dec 2024   Data Analytics & GenAI Trainee · AICTE · VOIS for Tech · Vodafone Idea Foundation
 Aug 2023 ─ 2024  Campus Ambassador · GeeksforGeeks
 Jun ─ Aug 2023   AI Intern · IBM India — transformer stress-detection classifiers, 90% accuracy
 May ─ Sep 2023   Computer Vision Intern · MathWorks — CNN image classification in MATLAB
```

<details>
<summary><b>What I do day to day at Arya Omnitalk</b></summary>
<br/>

- Developer of **VIDS**: 7 models per node (6 TensorRT FP16 engines + PP-OCRv4), 126 ms median detect-and-track per frame on Jetson, operator alerts under 150 ms.
- Core engineer on **TMCS**: 26 concurrent streams on one GPU server, 7 incident rules, tamper-evident evidence.
- Built **vehicle re-identification** search on FAISS IVF for forensic investigations.
- Deploy with **systemd and Docker** on Jetson and Linux GPU servers; wrote 2,100+ tests for VIDS and 360 for TMCS.

</details>

---

## 🏆 Achievements & certifications

<table>
<tr>
<td width="50%" valign="top">

### 🏆 Awards
🥇 **AIR 1, National Champion** — Smart India Hackathon 2023 (team lead)
🥈 **University Rank 2** — SPPU Startup Olympiad 2025
🥉 **Global Runner-Up** — TIAA Global AI Hackathon

### 🎓 Education
**B.E. Electronics & Telecommunication**, First Class
Savitribai Phule Pune University · Dr. VVP College of Engineering · 2021–2025

</td>
<td width="50%" valign="top">

### 📜 Certifications
- Google — Deploy Multi-Agent Architectures (2026)
- Google — Engineer AI Agents with ADK (2026)
- Google Cloud Gen AI Academy APAC 2026
- Google Cloud — Build AI Agents with Enterprise Databases (2026)
- Microsoft — Intro to Machine Learning Concepts (2026)
- NVIDIA DLI — Getting Started with AI on Jetson Nano (2025)

</td>
</tr>
</table>

---

## ✍️ Latest writing

- 🔒 [Twelve cameras, one GPU: the lock that ate 90% of our frame time](https://shubhamkulkarni.me/blog/vids-12-cameras-one-gpu.html)
- 🐕 [The dog that never raised an alert: debugging a silent miss](https://shubhamkulkarni.me/blog/dog-that-never-alerted.html)
- 📈 [141K Google clicks in three months: building MHADA Pune Explorer](https://shubhamkulkarni.me/blog/mhada-explorer-141k-clicks.html)
- 🧱 [Building a production RAG pipeline](https://shubhamkulkarni.me/blog/rag-pipeline.html)

➡️ [All articles](https://shubhamkulkarni.me/blog/index.html)

---

## 📊 GitHub analytics

<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api?username=kulkarnishub377&show_icons=true&hide_border=true&count_private=true&theme=default&title_color=0077b6&icon_color=00b4d8"/>
  <img src="https://github-readme-stats.vercel.app/api?username=kulkarnishub377&show_icons=true&hide_border=true&count_private=true&theme=tokyonight&bg_color=0d1117&title_color=00b4d8&icon_color=00b4d8&text_color=c9d1d9" height="180" alt="GitHub stats"/>
</picture>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=kulkarnishub377&layout=compact&hide_border=true&theme=default&title_color=0077b6"/>
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=kulkarnishub377&layout=compact&hide_border=true&theme=tokyonight&bg_color=0d1117&title_color=00b4d8&text_color=c9d1d9" height="180" alt="Top languages"/>
</picture>

<br/>

<img src="https://streak-stats.demolab.com?user=kulkarnishub377&theme=tokyonight&hide_border=true&background=0d1117&ring=00b4d8&fire=ff6b35&currStreakLabel=00b4d8" height="170" alt="GitHub streak"/>
<img src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=kulkarnishub377&theme=tokyonight&utcOffset=5.5" height="170" alt="Productive time"/>

<br/>

<img src="https://github-profile-trophy.vercel.app/?username=kulkarnishub377&theme=darkhub&no-frame=true&row=1&column=7&margin-w=8" alt="Trophies"/>

</div>

### 🐍 Contribution activity

<div align="center">
<img src="https://raw.githubusercontent.com/kulkarnishub377/kulkarnishub377/output/github-contribution-grid-snake-ocean.svg" width="100%" alt="Contribution snake"/>
</div>

---

## 🤝 Let's connect

I'm looking for roles in **computer vision, edge AI, ML and GenAI engineering**, especially where models have to run in real time on real hardware. If that sounds like your team, I'd like to hear about it.

<div align="center">

<a href="mailto:21shubhamkulkarni@gmail.com"><img src="https://img.shields.io/badge/Email-21shubhamkulkarni%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
<a href="https://www.linkedin.com/in/shubhkulk21/"><img src="https://img.shields.io/badge/LinkedIn-shubhkulk21-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="https://shubhamkulkarni.me"><img src="https://img.shields.io/badge/Portfolio-shubhamkulkarni.me-00B4D8?style=for-the-badge&logo=googlechrome&logoColor=white"/></a>

<br/><br/>

*Building AI systems from models to production.* 🚀

<img src="https://capsule-render.vercel.app/api?type=waving&height=110&color=0:00b4d8,50:0077b6,100:03045e&section=footer" width="100%" alt="footer"/>

</div>
