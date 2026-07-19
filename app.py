from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import math

from predict import predict_password
from feature_extractor import extract_features

app = FastAPI(
    title="Password Strength Checker API",
    description="Advanced password strength checker with detailed analysis",
    version="1.0.0"
)

# Add CORS middleware to allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PasswordRequest(BaseModel):
    password: str


def calculate_entropy(password):
    """Calculate Shannon entropy of the password"""
    if not password:
        return 0
    
    charset_size = 0
    if any(c.isupper() for c in password):
        charset_size += 26
    if any(c.islower() for c in password):
        charset_size += 26
    if any(c.isdigit() for c in password):
        charset_size += 10
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password):
        charset_size += 32
    
    if charset_size == 0:
        return 0
    
    entropy = len(password) * math.log2(charset_size)
    return round(entropy, 2)


def calculate_score(password):
    """Calculate password strength score (0-100)"""
    score = 0
    
    # Length score
    length = len(password)
    score += min(length * 5, 30)  # Max 30 points
    
    # Character variety
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password)
    
    variety_score = sum([has_upper, has_lower, has_digit, has_special]) * 15
    score += variety_score  # Max 60 points
    
    # Uniqueness
    unique_chars = len(set(password))
    score += min(unique_chars * 2, 10)  # Max 10 points
    
    return min(score, 100)


def calculate_crack_time(password):
    """
    Calculate estimated time to crack the password
    Assumes 1 trillion attempts per second (modern GPU)
    """
    charset_size = 0
    if any(c.isupper() for c in password):
        charset_size += 26
    if any(c.islower() for c in password):
        charset_size += 26
    if any(c.isdigit() for c in password):
        charset_size += 10
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password):
        charset_size += 32
    
    if charset_size == 0:
        return "Instant"
    
    # Total possible combinations
    total_combinations = charset_size ** len(password)
    
    # Average attempts needed (half of total)
    average_attempts = total_combinations / 2
    
    # Attempts per second (1 trillion for modern GPU)
    attempts_per_second = 1e12
    
    # Time in seconds
    seconds = average_attempts / attempts_per_second
    
    # Convert to human readable format
    if seconds < 1:
        return "Instant"
    elif seconds < 60:
        return f"{seconds:.1f} seconds"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f} minutes"
    elif seconds < 86400:
        hours = seconds / 3600
        return f"{hours:.1f} hours"
    elif seconds < 2592000:
        days = seconds / 86400
        return f"{days:.1f} days"
    elif seconds < 31536000:
        months = seconds / 2592000
        return f"{months:.1f} months"
    else:
        years = seconds / 31536000
        if years > 1000000:
            return "1,000,000+ years"
        return f"{years:.1f} years"


def get_suggestions(password):
    """Generate improvement suggestions"""
    suggestions = []
    
    if len(password) < 12:
        suggestions.append("Use at least 12 characters for better security")
    
    if not any(c.isupper() for c in password):
        suggestions.append("Add uppercase letters (A-Z)")
    
    if not any(c.islower() for c in password):
        suggestions.append("Add lowercase letters (a-z)")
    
    if not any(c.isdigit() for c in password):
        suggestions.append("Add numbers (0-9)")
    
    if not any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password):
        suggestions.append("Add special characters (!@#$%^&*)")
    
    if len(set(password)) < len(password) * 0.7:
        suggestions.append("Avoid repeating characters")
    
    return suggestions


@app.get("/")
def home():
    return {
        "message": "Password Strength Checker API is Running",
        "version": "1.0.0",
        "endpoints": {
            "GET /": "Home",
            "POST /predict": "Check password strength"
        }
    }


@app.post("/predict")
def predict(request: PasswordRequest):
    strength_label = predict_password(request.password)
    features = extract_features(request.password)
    
    score = calculate_score(request.password)
    entropy = calculate_entropy(request.password)
    crack_time = calculate_crack_time(request.password)
    suggestions = get_suggestions(request.password)
    
    return {
        "password": request.password,
        "strength": strength_label,
        "score": score,
        "length": features[0],
        "uppercase": features[1],
        "lowercase": features[2],
        "digits": features[3],
        "special_chars": features[4],
        "unique_chars": features[5],
        "entropy": entropy,
        "crack_time": crack_time,
        "suggestions": suggestions if suggestions else ["Your password is strong!"]
    }