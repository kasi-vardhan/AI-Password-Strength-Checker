import { useState, useEffect } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [data, setData] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [copied, setCopied] = useState(false);

  // Load history from localStorage
  useEffect(() => {
    const savedHistory = localStorage.getItem("passwordHistory");
    if (savedHistory) {
      setHistory(JSON.parse(savedHistory));
    }
  }, []);

  // Save history to localStorage
  useEffect(() => {
    localStorage.setItem("passwordHistory", JSON.stringify(history));
  }, [history]);

  const checkPassword = async () => {
    if (!password) return;

    setLoading(true);
    try {
      const res = await axios.post("http://127.0.0.1:8000/predict", {
        password: password,
      });

      setData(res.data);

      // Add to history
      const newEntry = {
        id: Date.now(),
        password: password,
        strength: res.data.strength,
        score: res.data.score,
        timestamp: new Date().toLocaleTimeString(),
      };
      setHistory([newEntry, ...history.slice(0, 9)]);
    } catch (err) {
      console.error(err);
      alert("Error checking password. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const generatePassword = () => {
    const upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    const lower = "abcdefghijklmnopqrstuvwxyz";
    const digits = "0123456789";
    const special = "!@#$%^&*()-_=+[]{}|;:,.<>?";

    const all = upper + lower + digits + special;
    let result = "";

    // Ensure at least one of each type
    result += upper[Math.floor(Math.random() * upper.length)];
    result += lower[Math.floor(Math.random() * lower.length)];
    result += digits[Math.floor(Math.random() * digits.length)];
    result += special[Math.floor(Math.random() * special.length)];

    // Fill the rest randomly
    for (let i = 4; i < 16; i++) {
      result += all[Math.floor(Math.random() * all.length)];
    }

    // Shuffle
    result = result
      .split("")
      .sort(() => Math.random() - 0.5)
      .join("");

    setPassword(result);
  };

  const copyToClipboard = () => {
    if (password) {
      navigator.clipboard.writeText(password);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  const copyGeneratedPassword = (pwd) => {
    navigator.clipboard.writeText(pwd);
    setPassword(pwd);
  };

  const deleteHistoryItem = (id) => {
    setHistory(history.filter((item) => item.id !== id));
  };

  const getStrengthColor = (strength) => {
    switch (strength) {
      case "Weak":
        return "#ef4444";
      case "Medium":
        return "#f59e0b";
      case "Strong":
        return "#10b981";
      default:
        return "#9ca3af";
    }
  };

  const getScoreColor = (score) => {
    if (score < 40) return "#ef4444";
    if (score < 60) return "#f59e0b";
    if (score < 80) return "#3b82f6";
    return "#10b981";
  };

  return (
    <div className="container">
      <header className="header">
        <h1>🔐 AI Password Strength Analyzer</h1>
        <p>Get real-time feedback on your password security</p>
      </header>

      <main className="main-content">
        {/* Input Section */}
        <div className="card input-card">
          <div className="input-group">
            <div className="password-input-wrapper">
              <input
                type={showPassword ? "text" : "password"}
                placeholder="Enter your password..."
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                onKeyPress={(e) => e.key === "Enter" && checkPassword()}
                className="password-input"
              />
              <button
                className="icon-btn toggle-password"
                onClick={() => setShowPassword(!showPassword)}
                title={showPassword ? "Hide password" : "Show password"}
              >
                {showPassword ? "👁️" : "🙈"}
              </button>
              {password && (
                <button
                  className="icon-btn copy-btn"
                  onClick={copyToClipboard}
                  title="Copy password"
                >
                  {copied ? "✓" : "📋"}
                </button>
              )}
            </div>
          </div>

          <div className="button-group">
            <button
              className="primary-btn check-btn"
              onClick={checkPassword}
              disabled={loading || !password}
            >
              {loading ? "Analyzing..." : "Check Password"}
            </button>
            <button className="secondary-btn generate-btn" onClick={generatePassword}>
              🔑 Generate Password
            </button>
          </div>
        </div>

        {/* Analysis Results */}
        {data && (
          <div className="results-section">
            {/* Strength Meter */}
            <div className="card strength-card">
              <div className="strength-header">
                <h2>Password Strength</h2>
                <span
                  className="strength-badge"
                  style={{ backgroundColor: getStrengthColor(data.strength) }}
                >
                  {data.strength}
                </span>
              </div>

              <div className="strength-meter">
                <div className="meter-bar-container">
                  <div
                    className="meter-bar"
                    style={{
                      width: `${data.score}%`,
                      backgroundColor: getScoreColor(data.score),
                    }}
                  />
                </div>
                <div className="score-text">Score: {data.score}/100</div>
              </div>
            </div>

            {/* Detailed Stats */}
            <div className="stats-grid">
              <div className="stat-card">
                <div className="stat-label">Length</div>
                <div className="stat-value">{data.length}</div>
              </div>
              <div className="stat-card">
                <div className="stat-label">Unique Chars</div>
                <div className="stat-value">{data.unique_chars}</div>
              </div>
              <div className="stat-card">
                <div className="stat-label">Entropy</div>
                <div className="stat-value">{data.entropy}</div>
              </div>
              <div className="stat-card">
                <div className="stat-label">Crack Time</div>
                <div className="stat-value cracktime">{data.crack_time}</div>
              </div>
            </div>

            {/* Character Composition */}
            <div className="card composition-card">
              <h3>Character Composition</h3>
              <div className="composition-grid">
                <div className="composition-item">
                  <span className="comp-label">Uppercase</span>
                  <span className="comp-count">{data.uppercase}</span>
                </div>
                <div className="composition-item">
                  <span className="comp-label">Lowercase</span>
                  <span className="comp-count">{data.lowercase}</span>
                </div>
                <div className="composition-item">
                  <span className="comp-label">Digits</span>
                  <span className="comp-count">{data.digits}</span>
                </div>
                <div className="composition-item">
                  <span className="comp-label">Special</span>
                  <span className="comp-count">{data.special_chars}</span>
                </div>
              </div>
            </div>

            {/* Suggestions */}
            {data.suggestions.length > 0 && (
              <div className="card suggestions-card">
                <h3>💡 Suggestions</h3>
                <ul className="suggestions-list">
                  {data.suggestions.map((suggestion, idx) => (
                    <li key={idx}>{suggestion}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}

        {/* Generated Password Preview */}
        {password && !data && (
          <div className="card">
            <p className="hint">Click "Check Password" to analyze your password</p>
          </div>
        )}
      </main>

      {/* Password History */}
      {history.length > 0 && (
        <div className="history-section">
          <h3>📜 Recent History</h3>
          <div className="history-list">
            {history.map((item) => (
              <div key={item.id} className="history-item">
                <div className="history-info">
                  <span className="history-pwd">••••••••</span>
                  <span
                    className="history-strength"
                    style={{ color: getStrengthColor(item.strength) }}
                  >
                    {item.strength}
                  </span>
                  <span className="history-score">{item.score}/100</span>
                  <span className="history-time">{item.timestamp}</span>
                </div>
                <button
                  className="delete-btn"
                  onClick={() => deleteHistoryItem(item.id)}
                  title="Delete"
                >
                  ✕
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default App;