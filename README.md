# 🎸 Strings – Your Virtual Guitar Companion

Strings is a web-based virtual guitar companion designed to generate realistic acoustic guitar accompaniment for singers.

The goal is to recreate the experience of playing an actual acoustic guitar through expressive strumming and fingerpicking patterns, allowing singers to practise, perform and create music without needing a physical guitar.

## 🎯 Project Vision

To build a realistic, interactive virtual guitarist that understands chords, notes, lyrics and rhythm, and produces natural-sounding acoustic guitar accompaniment.

## ✨ Planned Features

- Realistic acoustic guitar sound using high-quality instrument samples.
- Guitar chord and individual note input.
- Multiple strumming and fingerpicking patterns.
- Adjustable tempo and playback speed.
- Lyrics and chord synchronization.
- Real-time accompaniment playback.
- Vocal recording alongside guitar accompaniment.
- Audio mixing and export.
- Song and arrangement management.

## 🛠️ Technology Stack

### Frontend
- React
- TypeScript
- Vite
- Web Audio API
- Tone.js

### Backend
- Python
- FastAPI
- Uvicorn

### Database (Planned)
- PostgreSQL

## 📁 Project Structure

```text
Strings/
├── frontend/
│   └── src/
│       ├── components/
│       ├── features/
│       │   ├── songs/
│       │   ├── guitar/
│       │   ├── playback/
│       │   └── recording/
│       ├── hooks/
│       ├── services/
│       ├── types/
│       └── utils/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   └── requirements.txt
├── audio-assets/
│   ├── instruments/
│   ├── impulses/
│   └── licenses/
├── docs/
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Node.js
- Python 3.13+
- Git

### Frontend Setup

```powershell
cd frontend
npm install
npm run dev
```

### Backend Setup

```powershell
cd backend
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Backend API documentation:

http://localhost:8000/docs

## 🎼 Project Development Roadmap

1. Project foundation and environment setup.
2. Acoustic guitar sample library selection and integration.
3. Realistic guitar note playback.
4. Chord generation and playback.
5. Strumming engine.
6. Fingerpicking engine.
7. Lyrics and chord editor.
8. Lyrics and chord synchronization.
9. Playback controls and tempo adjustment.
10. Vocal recording and audio mixing.
11. Song management and database integration.
12. Testing, deployment and documentation.

## 👩‍💻 Author

**Archana Shetty**

Computer Science and Engineering Graduate | Full Stack Developer

---

*Just you, your voice, and a guitar that plays along.* 💙