# 🌱 AgriCare - Revolutionizing Agriculture with AI

AgriCare is a full-stack, AI-powered mobile platform designed to empower farmers and laborers by addressing critical agricultural challenges. It integrates real-time crop disease detection, multilingual accessibility, labor and resource management, and a scalable ecosystem to enhance productivity, reduce losses, and promote sustainable farming.

---

## 🚀 Preview
[![Watch the video](https://github.com/Yadav-Aayansh/Assets/blob/main/AgriCare/AgriCare.jpg)]()

---

## ✨ Key Features

- 🩺 Crop Disease Detection — PyTorch-powered deep learning pipeline diagnoses diseases for 10 major Indian crops *(Tomato, Potato, Mango, Maize, Sugarcane, Cotton, Banana, Onion, Wheat, Paddy)* with actionable treatment recommendations.

- 🗣️ Multilingual Text-to-Speech — Supports 12 Indian languages via Indic Parler TTS for accessible communication, with **icon-based navigation** and **low-literacy optimization**.

- 👨‍🌾 Labor Management — Farmers post labor requirements; laborers browse nearby jobs (1–10 km radius) with **real-time chat**, **role-based access**, and **negotiation features**. Powered by **Uber H3 geospatial indexing** for precise location-based job filtering.

- 🛠️ Agricultural Service Management — Farmers list idle machinery/services for rent, enabling resource sharing and extra income. **Location-based matching** via **Uber H3** ensures efficient service discovery within local areas.

- 📱 Mobile App — Built with React Native + Expo for seamless cross-platform use *(Android, iOS, Web)*.

- ⚡ Scalable Backend — FastAPI with async architecture powers high-performance APIs and real-time data processing.


---

## 🛠️ Tech Stack

| Layer         | Technologies                                                    |
|---------------|-----------------------------------------------------------------|
| **Frontend**  | React Native, Expo Router, Firebase, TypeScript                 |
| **Backend**   | FastAPI, SQLAlchemy, Alembic, Redis, Firebase Admin, JWT        |
| **ML Models** | PyTorch, ResNet, IndicTTS (Parler), Transformers                |
| **Infra**     | Docker, Uvicorn, Redis, PostgreSQL, Uber H3                    |
| **Tools**     | Python-dotenv, aiohttp, aiosmtplib, Alembic, Jupyter            |

---

## 📂 Project Structure

```
AgriCare/
├── client/                # React Native mobile app (Expo)
│   ├── app/               # App routes and pages
│   ├── components/        # Reusable UI components
│   ├── contexts/          # React context for auth and language
│   ├── hooks/             # Custom React hooks
│   ├── types/             # TypeScript type definitions
│   └── utils/             # Utility functions (e.g., Firebase, i18n)
├── server/                # FastAPI backend
│   ├── api/               # API routes for auth, jobs, services
│   ├── models/            # SQLAlchemy database models
│   ├── schemas/           # Pydantic schemas for validation
│   └── utils/             # Backend utilities (e.g., Firebase, Redis)
├── models/                # ML microservices
│   ├── disease-detector/  # Crop disease detection service
│   └── text-to-speech/    # IndicTTS text-to-speech service
├── notebooks/             # Jupyter notebooks for model training
├── docs/                  # Documentation and ML metrics
└── README.md
```

---

## ⚙️ Installation Steps

### 1. Clone the Repository
```bash
git clone https://github.com/Yadav-Aayansh/AgriCare.git
cd AgriCare
```

### 2. Configure the Backend Environment

#### a. Create and Activate Virtual Environment
```bash
python -m venv server/venv
```
- **Linux/macOS**:
  ```bash
  source server/venv/bin/activate
  ```
- **Windows**:
  ```bash
  server\venv\Scripts\activate
  ```

#### b. Install Backend Dependencies
```bash
pip install -r server/requirements.txt
```

### 3. Launch the FastAPI Backend
#### a. Start the Backend Server
```bash
uvicorn server.main:app --reload --port 6969
```

### 4. Set Up Machine Learning Microservices

#### a. Configure Crop Disease Detection Service
```bash
cd models/disease-detector
pip install -r requirements.txt
```
#### b. Launch Crop Disease Detection Service
```bash
uvicorn api:app --reload --port 8080
```

#### c. Configure Text-to-Speech Service
```bash
cd ../text-to-speech
pip install -r requirements.txt
```
#### d. Launch Text-to-Speech Service
```bash
uvicorn app:app --reload --port 8000
```

### 5. Configure and Run the Frontend

#### a. Navigate to Frontend Directory
```bash
cd ../../client
```
#### b. Install Frontend Dependencies
```bash
npm install
```
#### c. Run the Frontend Development Server
```bash
npm run dev
```

### 5. Model Training 📊
Training notebooks in `notebooks/` cover:  
- Tomato  
- Potato  
- Mango  
- Maize  
- Sugarcane  
- Cotton  
- Banana  
- Onion  
- Wheat  
- Paddy  

> Includes annotated datasets and data augmentation pipelines.

---

## 📜 License
MIT © Aayansh Yadav

<p align="center">Made with 💚 for farmers and laborers worldwide</p>
