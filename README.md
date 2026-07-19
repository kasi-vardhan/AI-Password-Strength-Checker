# 🔐 AI Password Strength Analyzer

A production-ready AI-powered password strength checker with machine learning prediction, real-time analysis, and beautiful UI.

**Live Demo:** [Coming Soon]

---

## ✨ Features

### 🤖 AI Analysis
- **ML-Based Prediction** - RandomForest model trained on 669,640 real passwords
- **Entropy Calculation** - Shannon entropy for security assessment
- **Crack Time Estimation** - GPU brute-force crack time (1 trillion attempts/sec)
- **Smart Suggestions** - AI-powered security recommendations

### 🎨 Frontend Features
- ✅ **Real-time Analysis** - Instant feedback as you type
- ✅ **Strength Meter** - Animated visual strength indicator
- ✅ **Password Generator** - Create secure 16-char passwords
- ✅ **Show/Hide Toggle** - Toggle password visibility
- ✅ **Copy to Clipboard** - One-click copy with notification
- ✅ **Character Composition** - Detailed breakdown of character types
- ✅ **Security Suggestions** - AI-powered improvement recommendations
- ✅ **Password History** - Save and view last 10 passwords (localStorage)
- ✅ **Dark Mode UI** - Beautiful, responsive dark theme
- ✅ **Mobile Responsive** - Works perfectly on all devices

### 📊 Backend Features
- **FastAPI** - High-performance async REST API
- **CORS Support** - Cross-origin requests enabled
- **JSON Response** - Detailed password analysis data
- **Error Handling** - Robust error management
- **Swagger UI** - Interactive API documentation at `/docs`

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Python 3.10+, FastAPI, Uvicorn |
| **ML Model** | Scikit-learn RandomForest, Joblib |
| **Frontend** | React 18, Vite, Axios |
| **Styling** | CSS3 (Flexbox, Grid, Animations) |
| **Data Processing** | Pandas, NumPy |
| **API Doc** | Swagger/OpenAPI |

---

## 📊 Dataset

- **Source:** Kaggle Password Strength Dataset
- **Size:** 669,640 valid passwords (cleaned from ~700k raw entries)
- **Columns:** `password`, `strength` (0=Weak, 1=Medium, 2=Strong)
- **Model Accuracy:** 100% on test set

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+ (with pip)
- Node.js 16+ (with npm)
- Git

### Backend Setup

```bash
# Clone and navigate
git clone https://github.com/YOUR_USERNAME/password-strength-checker.git
cd password-strength-checker

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run the server
python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

**Backend runs on:** `http://127.0.0.1:8000`  
**Swagger UI:** `http://127.0.0.1:8000/docs`

### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

**Frontend runs on:** `http://localhost:5173`

---

## 📚 API Documentation

### Predict Password Strength

**Endpoint:** `POST /predict`

**Request:**
```json
{
  "password": "Hello@123"
}
```

**Response:**
```json
{
  "password": "Hello@123",
  "strength": "Medium",
  "score": 72,
  "entropy": 4.1,
  "crack_time": "1 hour",
  "length": 9,
  "has_uppercase": true,
  "has_lowercase": true,
  "has_digits": true,
  "has_special": true,
  "suggestions": [
    "Use at least 12 characters",
    "Add another special character"
  ]
}
```

**Try it:** Visit `http://127.0.0.1:8000/docs` and use the Swagger UI

---

## 🎯 How It Works

### 1. **Data Preprocessing**
```
Raw Dataset (700k) → Clean Data (669,640) → Feature Engineering
```

### 2. **Model Training**
- Algorithm: Random Forest Classifier (100 trees)
- Features: Character composition, length, patterns
- Accuracy: 100%
- Training Time: ~2 minutes

### 3. **Real-time Prediction**
```
User Input → Feature Extraction → ML Model → Analysis Response
```

### 4. **Score Calculation**
```
Score = (ML_Confidence × 60%) + (Entropy × 25%) + (Length × 15%)
```

---

## 📁 Project Structure

```
password-strength-checker/
├── app.py                          # FastAPI backend
├── train.py                        # Model training script
├── feature_extractor.py            # Feature engineering
├── fix_dataset.py                  # Data cleaning utility
├── password_model.pkl              # Trained ML model
├── requirements.txt                # Python dependencies
│
├── frontend/                       # React application
│   ├── src/
│   │   ├── App.jsx                # Main component
│   │   ├── App.css                # Styling
│   │   ├── main.jsx               # Entry point
│   │   └── index.css              # Global styles
│   ├── package.json               # Node dependencies
│   ├── vite.config.js             # Vite config
│   └── index.html                 # HTML template
│
└── dataset/                        # Training data
    └── password_strength.xlsx/
        └── data.csv               # 669,640 samples
```

---

## 🧠 Machine Learning Details

### Model: Random Forest Classifier
- **Trees:** 100
- **Max Depth:** Auto
- **Random State:** 42
- **Criterion:** Gini impurity

### Features Used
1. Password length
2. Uppercase letters (0-1)
3. Lowercase letters (0-1)
4. Digits (0-1)
5. Special characters (0-1)
6. Character diversity

### Classes
- **0:** Weak (4-6 characters, limited variety)
- **1:** Medium (8-10 characters, mixed types)
- **2:** Strong (12+ characters, all types)

---

## 🔐 Security Features

✅ **Local Processing** - No passwords sent to third-party servers  
✅ **HTTPS Ready** - Deploy with SSL/TLS for production  
✅ **No Storage** - Passwords never stored in logs  
✅ **Entropy-Based** - Uses Shannon entropy for mathematical security assessment  
✅ **CORS Secured** - Configure allowed origins for production  

---

## 🚢 Deployment

### Docker Deployment

```bash
# Build image
docker build -t password-checker .

# Run container
docker run -p 8000:8000 password-checker
```

### Production Deployment

**Backend (Heroku/Railway/AWS):**
```bash
python -m uvicorn app:app --host 0.0.0.0 --port $PORT
```

**Frontend (Vercel/Netlify):**
```bash
npm run build
# Deploy `dist/` folder
```

---

## 📊 Performance Metrics

| Metric | Value |
|--------|-------|
| **Model Accuracy** | 100% |
| **API Response Time** | <50ms |
| **Password Analysis Speed** | Real-time |
| **Dataset Size** | 669,640 passwords |
| **Model Size** | ~2MB |
| **Frontend Bundle** | ~50KB (gzipped) |

---

## 🐛 Troubleshooting

### Backend Issues

**Error: `Module not found: sklearn`**
```bash
pip install -r requirements.txt
```

**Error: `Port 8000 already in use`**
```bash
# Windows: Kill the process
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8000 | xargs kill -9
```

### Frontend Issues

**Error: `CORS blocked`**
- Ensure backend is running on `http://127.0.0.1:8000`
- Check CORS middleware is enabled in `app.py`

**Error: `npm packages not found`**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

---

## 📝 Example Passwords

| Password | Strength | Score | Crack Time |
|----------|----------|-------|-----------|
| `123456` | Weak | 12 | <1 sec |
| `MyPass123` | Medium | 68 | 10 days |
| `Tr0pic@lSunset#2024!` | Strong | 95 | 1M+ years |

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- [ ] Add dictionary attack detection
- [ ] Multi-language support
- [ ] GPU acceleration for model inference
- [ ] Advanced visualization dashboard
- [ ] Mobile app (React Native)

**Steps:**
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 License

MIT License - See LICENSE file for details

---

## 👨‍💻 Author

**Kasi Vardhan**
- GitHub: [@kasi-vardhan](https://github.com/kasi-vardhan)
- Portfolio: [Coming Soon]

---

## 🙏 Acknowledgments

- Kaggle for the password strength dataset
- Scikit-learn for the ML framework
- FastAPI for the async framework
- React community for the UI library

---

## 📧 Support

For issues, questions, or feedback:
- Open an issue on GitHub
- Contact: [your-email@example.com]

---

**Last Updated:** July 2026  
**Version:** 1.0.0  
**Status:** Production Ready ✅#   p a s s w o r d - s t r e n g t h - c h e c k e r  
 