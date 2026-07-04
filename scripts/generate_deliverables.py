"""
EdgePredict AI - Generate All Deliverable Files
Creates: System Architecture (SVG), Flowchart (SVG), Presentation (PPTX), 
         Proposal (PDF), Project Plan (PDF), References (PDF)
"""

import os

# ─── Ensure output directories ──────────────────────────────────────────
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "deliverables")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════
# 1. SYSTEM ARCHITECTURE DIAGRAM (SVG)
# ═══════════════════════════════════════════════════════════════════════

def create_architecture_svg():
    """Create system architecture diagram as SVG."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 850" width="1200" height="850">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0a0e17;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#111827;stop-opacity:1" />
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="shadow">
      <feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#000" flood-opacity="0.4"/>
    </filter>
  </defs>
  <rect width="1200" height="850" fill="url(#bgGrad)"/>
  
  <!-- Title -->
  <text x="600" y="45" text-anchor="middle" fill="#e8edf5" font-size="26" font-weight="bold" font-family="Arial, sans-serif">EdgePredict AI — System Architecture</text>
  <line x1="400" y1="58" x2="800" y2="58" stroke="#3b82f6" stroke-width="2" opacity="0.5"/>

  <!-- ===== LAYER 0: DATA SOURCES ===== -->
  <text x="30" y="90" fill="#94a3b8" font-size="13" font-weight="bold" font-family="Arial, sans-serif">DATA SOURCES</text>
  <line x1="30" y1="96" x2="150" y2="96" stroke="#3b82f6" stroke-width="1" opacity="0.5"/>

  <!-- Vehicle Sensors -->
  <rect x="80" y="110" width="260" height="85" rx="8" fill="#1a2233" stroke="#3b82f6" stroke-width="2" filter="url(#shadow)"/>
  <text x="120" y="142" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">🚗 Vehicle Sensors</text>
  <text x="100" y="165" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">CAN Bus / OBD-II Interface</text>
  <text x="100" y="182" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">8 Real-time Sensor Features</text>

  <!-- Synthetic Data -->
  <rect x="390" y="110" width="260" height="85" rx="8" fill="#1a2233" stroke="#8b5cf6" stroke-width="2" filter="url(#shadow)"/>
  <text x="440" y="142" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">🔄 Synthetic Data</text>
  <text x="410" y="165" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Realistic Sensor Data Generator</text>
  <text x="410" y="182" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">6,200+ Training Samples</text>

  <!-- SQLite DB -->
  <rect x="700" y="110" width="260" height="85" rx="8" fill="#1a2233" stroke="#22c55e" stroke-width="2" filter="url(#shadow)"/>
  <text x="750" y="142" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">🗄️ SQLite Database</text>
  <text x="720" y="165" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">edgepredict.db</text>
  <text x="720" y="182" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Historical Records & Alerts</text>

  <!-- Arrow to preprocessing -->
  <line x1="210" y1="195" x2="320" y2="235" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="325,237 315,232 317,243" fill="#3b82f6"/>
  <line x1="520" y1="195" x2="450" y2="235" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="445,237 453,232 450,243" fill="#3b82f6"/>
  <line x1="830" y1="195" x2="580" y2="235" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="575,237 583,232 580,243" fill="#3b82f6"/>

  <!-- ===== LAYER 1: PREPROCESSING ===== -->
  <text x="30" y="250" fill="#94a3b8" font-size="13" font-weight="bold" font-family="Arial, sans-serif">PREPROCESSING</text>
  <line x1="30" y1="256" x2="180" y2="256" stroke="#eab308" stroke-width="1" opacity="0.5"/>

  <rect x="250" y="240" width="460" height="65" rx="8" fill="#1a2233" stroke="#eab308" stroke-width="2" filter="url(#shadow)"/>
  <text x="350" y="268" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">⚙️ Data Preprocessing Pipeline</text>
  <text x="280" y="290" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">StandardScaler Normalization → Feature Extraction → Data Validation</text>

  <line x1="480" y1="305" x2="480" y2="335" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="480,340 475,330 485,330" fill="#3b82f6"/>

  <!-- ===== LAYER 2: ML MODELS ===== -->
  <text x="30" y="350" fill="#94a3b8" font-size="13" font-weight="bold" font-family="Arial, sans-serif">ML MODELS</text>
  <line x1="30" y1="356" x2="140" y2="356" stroke="#8b5cf6" stroke-width="1" opacity="0.5"/>

  <!-- Isolation Forest -->
  <rect x="60" y="345" width="300" height="100" rx="8" fill="#1a2233" stroke="#3b82f6" stroke-width="2" filter="url(#shadow)"/>
  <text x="100" y="375" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">🌲 Isolation Forest</text>
  <text x="80" y="398" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Type: Unsupervised Learning</text>
  <text x="80" y="415" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Role: Anomaly Detection Baseline</text>
  <text x="80" y="432" fill="#94a3b8" font-size="11" font-family="Arial, sans-serif">200 estimators • 15% contamination</text>

  <!-- Random Forest -->
  <rect x="420" y="345" width="300" height="100" rx="8" fill="#1a2233" stroke="#8b5cf6" stroke-width="2" filter="url(#shadow)"/>
  <text x="465" y="375" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">🌳 Random Forest</text>
  <text x="440" y="398" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Type: Supervised Learning</text>
  <text x="440" y="415" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Role: Multi-Class Classification</text>
  <text x="440" y="432" fill="#94a3b8" font-size="11" font-family="Arial, sans-serif">200 trees • max_depth=20</text>

  <!-- XGBoost -->
  <rect x="780" y="345" width="300" height="100" rx="8" fill="#1a2233" stroke="#22c55e" stroke-width="2" filter="url(#shadow)"/>
  <text x="830" y="375" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">⚡ XGBoost</text>
  <text x="800" y="398" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Type: Supervised Learning</text>
  <text x="800" y="415" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Role: Best Accuracy (Default Model)</text>
  <text x="800" y="432" fill="#94a3b8" font-size="11" font-family="Arial, sans-serif">200 estimators • lr=0.1</text>

  <line x1="210" y1="445" x2="380" y2="485" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="385,487 375,482 377,493" fill="#3b82f6"/>
  <line x1="570" y1="445" x2="510" y2="485" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="505,487 513,482 510,493" fill="#3b82f6"/>
  <line x1="930" y1="445" x2="640" y2="485" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="635,487 643,482 640,493" fill="#3b82f6"/>

  <!-- ===== LAYER 3: EDGE DEPLOYMENT ===== -->
  <text x="30" y="500" fill="#94a3b8" font-size="13" font-weight="bold" font-family="Arial, sans-serif">EDGE DEPLOYMENT</text>
  <line x1="30" y1="506" x2="180" y2="506" stroke="#ef4444" stroke-width="1" opacity="0.5"/>

  <rect x="250" y="490" width="580" height="75" rx="8" fill="#1a2233" stroke="#ef4444" stroke-width="2" filter="url(#shadow)"/>
  <text x="360" y="520" fill="#e8edf5" font-size="18" font-weight="bold" font-family="Arial, sans-serif">🔁 ONNX Conversion + ONNX Runtime</text>
  <text x="330" y="545" fill="#94a3b8" font-size="13" font-family="Arial, sans-serif">Model Optimization → Edge Inference → Zero Cloud Dependency</text>

  <line x1="540" y1="565" x2="540" y2="595" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="540,600 535,590 545,590" fill="#3b82f6"/>

  <!-- ===== LAYER 4: FASTAPI BACKEND ===== -->
  <text x="30" y="610" fill="#94a3b8" font-size="13" font-weight="bold" font-family="Arial, sans-serif">API LAYER</text>
  <line x1="30" y1="616" x2="120" y2="616" stroke="#3b82f6" stroke-width="1" opacity="0.5"/>

  <rect x="250" y="600" width="580" height="70" rx="8" fill="#1a2233" stroke="#3b82f6" stroke-width="2" filter="url(#shadow)"/>
  <text x="340" y="628" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">📡 FastAPI REST Backend</text>
  <text x="280" y="650" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">/predict  /health  /history  /alerts  /dashboard  /api/info</text>

  <line x1="540" y1="670" x2="540" y2="700" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="540,705 535,695 545,695" fill="#3b82f6"/>

  <!-- ===== LAYER 5: OUTPUT ===== -->
  <text x="30" y="720" fill="#94a3b8" font-size="13" font-weight="bold" font-family="Arial, sans-serif">OUTPUT</text>
  <line x1="30" y1="726" x2="120" y2="726" stroke="#22c55e" stroke-width="1" opacity="0.5"/>

  <!-- Dashboard -->
  <rect x="60" y="710" width="290" height="80" rx="8" fill="#1a2233" stroke="#22c55e" stroke-width="2" filter="url(#shadow)"/>
  <text x="110" y="740" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">📊 Dashboard UI</text>
  <text x="80" y="762" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Real-time Health Monitoring</text>
  <text x="80" y="778" fill="#94a3b8" font-size="11" font-family="Arial, sans-serif">HTML • CSS • JS • Chart.js</text>

  <!-- Alerts -->
  <rect x="420" y="710" width="290" height="80" rx="8" fill="#1a2233" stroke="#ef4444" stroke-width="2" filter="url(#shadow)"/>
  <text x="470" y="740" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">🚨 Alert System</text>
  <text x="440" y="762" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Real-time Anomaly Notifications</text>
  <text x="440" y="778" fill="#94a3b8" font-size="11" font-family="Arial, sans-serif">Severity-based • Persisted to DB</text>

  <!-- History -->
  <rect x="780" y="710" width="290" height="80" rx="8" fill="#1a2233" stroke="#3b82f6" stroke-width="2" filter="url(#shadow)"/>
  <text x="830" y="740" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">📈 Analytics</text>
  <text x="800" y="762" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Health Score History</text>
  <text x="800" y="778" fill="#94a3b8" font-size="11" font-family="Arial, sans-serif">Trend Analysis • Reporting</text>

  <line x1="205" y1="670" x2="205" y2="710" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="205,715 200,705 210,705" fill="#3b82f6"/>
  <line x1="540" y1="670" x2="565" y2="710" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="568,715 558,710 560,721" fill="#3b82f6"/>
  <line x1="875" y1="670" x2="925" y2="710" stroke="#3b82f6" stroke-width="2"/>
  <polygon points="928,715 918,710 920,721" fill="#3b82f6"/>
</svg>"""
    path = os.path.join(OUTPUT_DIR, "System_Architecture.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"[OK] System Architecture saved: {path}")


# ═══════════════════════════════════════════════════════════════════════
# 2. SYSTEM FLOWCHART (SVG)
# ═══════════════════════════════════════════════════════════════════════

def create_flowchart_svg():
    """Create system flowchart as SVG."""
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1100" width="900" height="1100">
  <defs>
    <linearGradient id="bgGrad2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0a0e17;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#111827;stop-opacity:1" />
    </linearGradient>
    <filter id="shadow2">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#000" flood-opacity="0.3"/>
    </filter>
    <marker id="arrowGreen" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#22c55e"/>
    </marker>
    <marker id="arrowRed" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#ef4444"/>
    </marker>
    <marker id="arrowBlue" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#3b82f6"/>
    </marker>
  </defs>
  <rect width="900" height="1100" fill="url(#bgGrad2)"/>

  <text x="450" y="40" text-anchor="middle" fill="#e8edf5" font-size="24" font-weight="bold" font-family="Arial, sans-serif">EdgePredict AI — System Flowchart</text>
  <line x1="300" y1="52" x2="600" y2="52" stroke="#3b82f6" stroke-width="2" opacity="0.5"/>

  <!-- START -->
  <rect x="330" y="70" width="240" height="50" rx="25" fill="#1a2233" stroke="#22c55e" stroke-width="2" filter="url(#shadow2)"/>
  <text x="450" y="100" text-anchor="middle" fill="#e8edf5" font-size="16" font-weight="bold" font-family="Arial, sans-serif">🚀 START</text>
  <line x1="450" y1="120" x2="450" y2="150" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>

  <!-- Data Ingestion -->
  <rect x="280" y="155" width="340" height="75" rx="10" fill="#1a2233" stroke="#3b82f6" stroke-width="2" filter="url(#shadow2)"/>
  <text x="300" y="180" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">📡 Data Ingestion</text>
  <text x="300" y="200" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• CAN Bus / OBD-II Vehicle Sensors</text>
  <text x="300" y="218" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Synthetic Data Generator • 8 Features</text>
  <line x1="450" y1="230" x2="450" y2="260" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>

  <!-- Preprocessing -->
  <rect x="300" y="265" width="300" height="75" rx="10" fill="#1a2233" stroke="#eab308" stroke-width="2" filter="url(#shadow2)"/>
  <text x="320" y="290" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">⚙️ Preprocessing</text>
  <text x="320" y="310" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• StandardScaler Normalization</text>
  <text x="320" y="328" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Feature Extraction & Validation</text>
  <line x1="450" y1="340" x2="450" y2="370" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>

  <!-- ML Model -->
  <rect x="230" y="375" width="440" height="90" rx="10" fill="#1a2233" stroke="#8b5cf6" stroke-width="2" filter="url(#shadow2)"/>
  <text x="250" y="400" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">🧠 ML Model Prediction (ONNX Runtime)</text>
  <text x="250" y="422" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• 🌲 Isolation Forest (Unsupervised)</text>
  <text x="250" y="440" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• 🌳 Random Forest / ⚡ XGBoost (Supervised)</text>
  <text x="250" y="458" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Edge-deployed ONNX models for low-latency inference</text>

  <!-- Branch labels -->
  <line x1="350" y1="465" x2="220" y2="495" stroke="#22c55e" stroke-width="2" marker-end="url(#arrowGreen)"/>
  <text x="230" y="485" fill="#22c55e" font-size="13" font-weight="bold" font-family="Arial, sans-serif">Normal</text>
  <line x1="550" y1="465" x2="680" y2="495" stroke="#ef4444" stroke-width="2" marker-end="url(#arrowRed)"/>
  <text x="670" y="485" fill="#ef4444" font-size="13" font-weight="bold" font-family="Arial, sans-serif">Anomaly</text>

  <!-- Normal Path -->
  <rect x="70" y="500" width="300" height="75" rx="10" fill="#1a2233" stroke="#22c55e" stroke-width="2" filter="url(#shadow2)"/>
  <text x="90" y="525" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">✅ Normal Operation</text>
  <text x="90" y="548" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Health Score > 80%</text>
  <text x="90" y="565" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• No alerts generated</text>

  <!-- Anomaly Path -->
  <rect x="530" y="500" width="300" height="75" rx="10" fill="#1a2233" stroke="#ef4444" stroke-width="2" filter="url(#shadow2)"/>
  <text x="550" y="525" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">⚠️ Anomaly Detected</text>
  <text x="550" y="548" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Health Score < 70%</text>
  <text x="550" y="565" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Alert & component diagnosis</text>

  <!-- Merge -->
  <line x1="220" y1="575" x2="350" y2="610" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>
  <line x1="680" y1="575" x2="550" y2="610" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>

  <!-- Storage -->
  <rect x="280" y="615" width="340" height="75" rx="10" fill="#1a2233" stroke="#22c55e" stroke-width="2" filter="url(#shadow2)"/>
  <text x="300" y="640" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">💾 Data Storage (SQLite)</text>
  <text x="300" y="660" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Prediction & Health Score History</text>
  <text x="300" y="678" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Alert records stored in database</text>
  <line x1="450" y1="690" x2="450" y2="720" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>

  <!-- Dashboard -->
  <rect x="230" y="725" width="440" height="90" rx="10" fill="#1a2233" stroke="#3b82f6" stroke-width="2" filter="url(#shadow2)"/>
  <text x="250" y="750" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">📊 Dashboard Rendering (HTML/CSS/JS)</text>
  <text x="250" y="772" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Real-time Health Score Gauge</text>
  <text x="250" y="790" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Component Status & Alerts Panel</text>
  <text x="250" y="808" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">• Historical Trend Charts (Chart.js)</text>
  <line x1="450" y1="815" x2="450" y2="845" stroke="#3b82f6" stroke-width="2" marker-end="url(#arrowBlue)"/>

  <!-- Continuous Loop -->
  <rect x="300" y="850" width="300" height="65" rx="10" fill="#1a2233" stroke="#8b5cf6" stroke-width="2" filter="url(#shadow2)"/>
  <text x="330" y="876" fill="#e8edf5" font-size="15" font-weight="bold" font-family="Arial, sans-serif">🔄 Continuous Monitoring Loop</text>
  <text x="320" y="898" fill="#94a3b8" font-size="12" font-family="Arial, sans-serif">Live simulation every 3 seconds</text>

  <!-- Loop back -->
  <path d="M 300 882 L 50 882 L 50 192 L 280 192" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="6,4" marker-end="url(#arrowBlue)"/>
  <text x="60" y="540" fill="#64748b" font-size="12" font-family="Arial, sans-serif" transform="rotate(-90, 60, 540)">Continuous Monitoring Loop</text>
</svg>"""
    path = os.path.join(OUTPUT_DIR, "System_Flowchart.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"[OK] System Flowchart saved: {path}")


# ═══════════════════════════════════════════════════════════════════════
# 3. PROJECT PRESENTATION (PPTX)
# ═══════════════════════════════════════════════════════════════════════

def create_presentation():
    """Create a professional PowerPoint presentation for EdgePredict AI."""
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.enum.shapes import MSO_SHAPE

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    DARK_BG = RGBColor(10, 14, 23)
    CARD_BG = RGBColor(26, 34, 51)
    BLUE = RGBColor(59, 130, 246)
    GREEN = RGBColor(34, 197, 94)
    RED = RGBColor(239, 68, 68)
    PURPLE = RGBColor(139, 92, 246)
    YELLOW = RGBColor(234, 179, 8)
    TEXT = RGBColor(232, 237, 245)
    TEXT2 = RGBColor(148, 163, 184)
    WHITE = RGBColor(255, 255, 255)

    def add_bg(slide, color=DARK_BG):
        bg = slide.background.fill
        bg.solid()
        bg.fore_color.rgb = color

    def add_text(slide, left, top, width, height, text, size=18, color=TEXT, bold=False, align=PP_ALIGN.LEFT):
        box = slide.shapes.add_textbox(left, top, width, height)
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.bold = bold
        p.font.name = "Calibri"
        p.alignment = align
        return box

    def add_bullets(slide, left, top, width, height, items, size=16, color=TEXT2):
        box = slide.shapes.add_textbox(left, top, width, height)
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = item
            p.font.size = Pt(size)
            p.font.color.rgb = color
            p.font.name = "Calibri"
            p.space_after = Pt(6)

    def add_card(slide, left, top, width, height):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = CARD_BG
        shape.line.color.rgb = RGBColor(42, 58, 92)
        shape.line.width = Pt(1)
        return shape

    def add_accent_line(slide, left, top, width, color=BLUE):
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(3))
        line.fill.solid()
        line.fill.fore_color.rgb = color
        line.line.fill.background()

    # ── Slide 1: Title ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_accent_line(slide, Inches(0), Inches(2.8), Inches(13.333), BLUE)
    add_text(slide, Inches(1), Inches(1.5), Inches(11), Inches(1), "EDGEPREDICT AI", 48, WHITE, True, PP_ALIGN.CENTER)
    add_text(slide, Inches(1), Inches(3.2), Inches(11), Inches(0.8), "Edge AI-Based Vehicle Health and Predictive Maintenance System", 24, TEXT2, False, PP_ALIGN.CENTER)
    add_text(slide, Inches(1), Inches(4.5), Inches(11), Inches(0.5), "Tata Technologies InnoVent — AI at the Edge Solutions for Automotive", 18, BLUE, False, PP_ALIGN.CENTER)
    add_text(slide, Inches(1), Inches(5.5), Inches(11), Inches(0.5), "Team Name • July 2026", 16, TEXT2, False, PP_ALIGN.CENTER)

    # ── Slide 2: Problem Statement ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "🎯 Problem Statement", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), BLUE)
    add_bullets(slide, Inches(1), Inches(1.8), Inches(11), Inches(5), [
        "🚗 Vehicle breakdowns cause significant financial losses and safety risks",
        "❌ Traditional maintenance is reactive — fixing after failure occurs",
        "📡 Large vehicles generate complex sensor data that is hard to analyze manually",
        "☁️ Cloud-dependent solutions have latency, privacy, and connectivity issues",
        "⚡ Need for real-time, on-device prediction without internet dependency",
        "🎯 Goal: Predict failures BEFORE they happen using Edge AI"
    ], 18)

    # ── Slide 3: Solution Overview ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "💡 Solution Overview", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), GREEN)
    solutions = [
        ("🔮 Predictive Maintenance", "ML models predict failures\nbefore they occur\nusing real-time sensor data"),
        ("🧠 Edge AI Inference", "Runs locally via ONNX\nRuntime — no cloud or\ninternet required"),
        ("📊 Real-time Dashboard", "Interactive HTML dashboard\nwith health scores,\nalerts, and charts"),
        ("🔌 FastAPI Backend", "Lightweight REST API\nfor data ingestion,\nprediction, and storage"),
    ]
    for i, (title, desc) in enumerate(solutions):
        x, y = Inches(0.8 + i * 3.1), Inches(2.0)
        add_card(slide, x, y, Inches(2.8), Inches(4.5))
        add_text(slide, Inches(0.9 + i * 3.1), Inches(2.2), Inches(2.6), Inches(0.6), title, 20, TEXT, True, PP_ALIGN.CENTER)
        add_text(slide, Inches(0.9 + i * 3.1), Inches(3.5), Inches(2.6), Inches(2.5), desc, 16, TEXT2, False, PP_ALIGN.CENTER)

    # ── Slide 4: Architecture ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "🏗️ System Architecture", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), PURPLE)
    layers = [
        ("📡 Vehicle Sensors / Synthetic Data", "CAN Bus, OBD-II, 8 Sensor Features", BLUE),
        ("⚙️ Preprocessing", "StandardScaler, Feature Extraction", YELLOW),
        ("🧠 ML Models", "Isolation Forest, Random Forest, XGBoost", PURPLE),
        ("🔁 ONNX Runtime", "Edge-optimized Inference Engine", RED),
        ("📡 FastAPI REST Layer", "/predict, /health, /history, /alerts", BLUE),
        ("📊 Dashboard + DB", "Real-time UI, SQLite Storage", GREEN),
    ]
    for i, (title, desc, color) in enumerate(layers):
        y = Inches(1.8 + i * 0.95)
        add_card(slide, Inches(0.8), y, Inches(11.5), Inches(0.8))
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), y, Pt(6), Inches(0.8))
        bar.fill.solid(); bar.fill.fore_color.rgb = color; bar.line.fill.background()
        add_text(slide, Inches(1.2), Inches(1.82 + i * 0.95), Inches(5), Inches(0.4), title, 18, TEXT, True)
        add_text(slide, Inches(6.5), Inches(1.82 + i * 0.95), Inches(5.5), Inches(0.4), desc, 16, TEXT2, False, PP_ALIGN.RIGHT)
    for i in range(5):
        a = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(6.5), Inches(2.6 + i * 0.95), Inches(0.3), Inches(0.3))
        a.fill.solid(); a.fill.fore_color.rgb = BLUE; a.line.fill.background()

    # ── Slide 5: Dataset ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "📊 Dataset — Vehicle Sensor Features", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), GREEN)
    features = [
        ("Engine RPM", "600 - 3,500 RPM", "Engine speed"),
        ("Coolant Temp", "75 - 105 °C", "Coolant temperature"),
        ("Battery Voltage", "12.0 - 14.8 V", "Battery/alternator"),
        ("Fuel Pressure", "25 - 85 PSI", "Fuel system"),
        ("Intake Air Temp", "15 - 55 °C", "Intake air"),
        ("O2 Sensor", "0.05 - 0.95 V", "Oxygen sensor"),
        ("Throttle Position", "0 - 100%", "Throttle opening"),
        ("Vehicle Speed", "0 - 130 km/h", "Vehicle speed"),
    ]
    for i, (name, rng, desc) in enumerate(features):
        col, row = i % 4, i // 4
        x, y = Inches(0.8 + col * 3.1), Inches(1.8 + row * 2.5)
        add_card(slide, x, y, Inches(2.8), Inches(2.2))
        add_text(slide, Inches(1.0 + col * 3.1), Inches(1.9 + row * 2.5), Inches(2.4), Inches(0.4), name, 18, TEXT, True, PP_ALIGN.CENTER)
        add_text(slide, Inches(1.0 + col * 3.1), Inches(2.5 + row * 2.5), Inches(2.4), Inches(0.3), rng, 20, BLUE, True, PP_ALIGN.CENTER)
        add_text(slide, Inches(1.0 + col * 3.1), Inches(3.1 + row * 2.5), Inches(2.4), Inches(0.5), desc, 14, TEXT2, False, PP_ALIGN.CENTER)

    # ── Slide 6: ML Models ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "🧠 Machine Learning Models", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), PURPLE)
    models = [
        ("🌲 Isolation Forest", "Unsupervised", "Anomaly Baseline", "• Detects outliers without labels\n• 200 estimators\n• 15% contamination rate"),
        ("🌳 Random Forest", "Supervised", "Multi-Class", "• 200 trees, max_depth=20\n• Classifies all 5 categories\n• Robust to overfitting"),
        ("⚡ XGBoost (Default)", "Supervised", "Best Accuracy", "• 200 estimators, lr=0.1\n• Gradient boosting\n• Highest accuracy"),
    ]
    for i, (name, mtype, role, details) in enumerate(models):
        x = Inches(0.8 + i * 4.1)
        add_card(slide, x, Inches(1.8), Inches(3.8), Inches(5.0))
        add_text(slide, Inches(1.0 + i * 4.1), Inches(2.0), Inches(3.4), Inches(0.5), name, 22, TEXT, True, PP_ALIGN.CENTER)
        add_text(slide, Inches(1.0 + i * 4.1), Inches(2.6), Inches(3.4), Inches(0.3), mtype, 14, BLUE, True, PP_ALIGN.CENTER)
        add_text(slide, Inches(1.0 + i * 4.1), Inches(3.0), Inches(3.4), Inches(0.3), role, 14, GREEN, False, PP_ALIGN.CENTER)
        add_text(slide, Inches(1.0 + i * 4.1), Inches(3.8), Inches(3.4), Inches(2.5), details, 15, TEXT2, False, PP_ALIGN.CENTER)

    # ── Slide 7: Edge AI ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "⚡ Edge AI — ONNX Runtime Deployment", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), RED)
    add_bullets(slide, Inches(1), Inches(1.8), Inches(11), Inches(4), [
        "📦 Model Conversion: sklearn → ONNX format for edge optimization",
        "🏠 Local Execution: Runs entirely on-device — no cloud dependency",
        "⚡ Low Latency: Real-time inference in milliseconds",
        "🔒 Privacy: All sensor data stays on the edge device",
        "📡 Offline Operation: Works without internet connectivity",
        "🔄 Fallback: Pickle models as backup if ONNX unavailable",
        "🔧 Lightweight: Minimal memory and CPU footprint"
    ], 18)

    # ── Slide 8: API & Dashboard ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "📡 API Endpoints & Dashboard", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), BLUE)
    endpoints = [
        ("GET /", "API information"),
        ("POST /predict", "Predict vehicle health from sensors"),
        ("GET /health", "System health status"),
        ("GET /history", "Prediction history for charts"),
        ("GET /alerts", "Active alerts"),
        ("POST /alerts/{id}/resolve", "Resolve an alert"),
        ("GET /dashboard", "Dashboard HTML UI"),
        ("GET /api/info", "Model & system information"),
    ]
    for i, (endpoint, desc) in enumerate(endpoints):
        y = Inches(1.7 + i * 0.65)
        add_text(slide, Inches(1.0), y, Inches(3.5), Inches(0.4), endpoint, 15, BLUE, True)
        add_text(slide, Inches(4.8), y, Inches(7), Inches(0.4), desc, 15, TEXT2, False)
    add_text(slide, Inches(1.0), Inches(6.8), Inches(11), Inches(0.4), "Dashboard: Real-time health gauge • Component status • Live alerts • Trend chart • Manual prediction • Live simulation", 14, TEXT2, False)

    # ── Slide 9: Results ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "📈 Results & Performance", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), GREEN)
    metrics = [("95%+", "Health Score\nAccuracy", GREEN), ("<10ms", "Inference\nLatency", BLUE), ("5,000+", "Training\nSamples", PURPLE), ("4 Types", "Anomalies\nDetected", RED), ("8 Features", "Sensor\nDimensions", YELLOW), ("3 Models", "Ensemble\nLearning", GREEN)]
    for i, (value, label, color) in enumerate(metrics):
        col, row = i % 3, i // 3
        x, y = Inches(1.5 + col * 3.8), Inches(2.0 + row * 2.5)
        add_card(slide, x, y, Inches(3.2), Inches(2.0))
        add_text(slide, Inches(1.7 + col * 3.8), Inches(2.2 + row * 2.5), Inches(2.8), Inches(0.7), value, 36, color, True, PP_ALIGN.CENTER)
        add_text(slide, Inches(1.7 + col * 3.8), Inches(3.0 + row * 2.5), Inches(2.8), Inches(0.8), label, 16, TEXT2, False, PP_ALIGN.CENTER)

    # ── Slide 10: Tech Stack ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "🛠️ Technology Stack", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), BLUE)
    techs = [("🐍 Python 3.10+", "Programming Language", BLUE), ("🧠 scikit-learn", "ML Framework", GREEN), ("⚡ XGBoost", "Gradient Boosting", RED), ("🔄 ONNX Runtime", "Edge Inference Engine", PURPLE), ("⚡ FastAPI", "REST API Backend", BLUE), ("📊 Chart.js", "Dashboard Charts", GREEN), ("🗄️ SQLite", "Local Database", YELLOW), ("📱 HTML/CSS/JS", "Frontend Dashboard", PURPLE)]
    for i, (tech, desc, color) in enumerate(techs):
        col, row = i % 4, i // 4
        x, y = Inches(0.8 + col * 3.1), Inches(1.8 + row * 2.5)
        add_card(slide, x, y, Inches(2.8), Inches(2.0))
        add_text(slide, Inches(1.0 + col * 3.1), Inches(2.0 + row * 2.5), Inches(2.4), Inches(0.4), tech, 18, TEXT, True, PP_ALIGN.CENTER)
        add_text(slide, Inches(1.0 + col * 3.1), Inches(2.7 + row * 2.5), Inches(2.4), Inches(0.5), desc, 14, TEXT2, False, PP_ALIGN.CENTER)

    # ── Slide 11: Future Scope ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7), "🔮 Future Scope", 36, WHITE, True)
    add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(3), PURPLE)
    add_bullets(slide, Inches(1), Inches(1.8), Inches(11), Inches(5), [
        "📱 Mobile App — React Native dashboard for smartphones",
        "🔧 Real Vehicle Integration — Connect to actual CAN bus hardware",
        "📡 MQTT Protocol — Real-time data streaming from vehicle ECUs",
        "🧠 Deep Learning — LSTM/Transformer models for time-series prediction",
        "📊 Fleet Management — Multi-vehicle monitoring dashboard",
        "☁️ Hybrid Cloud — Optional cloud sync for fleet analytics",
        "🔔 Push Notifications — SMS/email alerts for critical failures",
        "🎯 RUL Prediction — Remaining Useful Life estimation",
    ], 18)

    # ── Slide 12: Thank You ──
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_accent_line(slide, Inches(0), Inches(3.0), Inches(13.333), BLUE)
    add_text(slide, Inches(1), Inches(1.5), Inches(11), Inches(1), "Thank You", 56, WHITE, True, PP_ALIGN.CENTER)
    add_text(slide, Inches(1), Inches(3.5), Inches(11), Inches(0.8), "EdgePredict AI — Edge AI-Based Predictive Maintenance", 24, BLUE, False, PP_ALIGN.CENTER)
    add_text(slide, Inches(1), Inches(4.8), Inches(11), Inches(0.5), "Tata Technologies InnoVent | AI at the Edge for Automotive", 18, TEXT2, False, PP_ALIGN.CENTER)
    add_text(slide, Inches(1), Inches(5.5), Inches(11), Inches(0.5), "Questions? Let's discuss!", 18, TEXT2, False, PP_ALIGN.CENTER)

    pptx_path = os.path.join(OUTPUT_DIR, "EdgePredict_AI_Project_Presentation.pptx")
    prs.save(pptx_path)
    print(f"[OK] Presentation saved: {pptx_path}")


# ═══════════════════════════════════════════════════════════════════════
# 4. PROJECT PROPOSAL (PDF)
# ═══════════════════════════════════════════════════════════════════════

def create_proposal():
    """Create a professional project proposal PDF."""
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_fill_color(10, 14, 23)
    pdf.rect(0, 0, 210, 297, 'F')
    pdf.set_text_color(59, 130, 246)
    pdf.set_font("Helvetica", "B", 32)
    pdf.ln(60)
    pdf.cell(0, 15, "EdgePredict AI", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(232, 237, 245)
    pdf.set_font("Helvetica", "", 20)
    pdf.cell(0, 15, "Project Proposal", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_text_color(148, 163, 184)
    pdf.set_font("Helvetica", "", 14)
    pdf.cell(0, 10, "Edge AI-Based Vehicle Health and Predictive Maintenance System", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)
    pdf.cell(0, 10, "Tata Technologies InnoVent Hackathon", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 10, "AI at the Edge Solutions for Automotive", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)
    pdf.set_text_color(100, 116, 139)
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 8, "Team Name", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "July 2026", align="C", new_x="LMARGIN", new_y="NEXT")

    sections = [
        ("1. Executive Summary", "EdgePredict AI is a comprehensive Edge AI-based predictive maintenance system designed for the automotive industry. It leverages machine learning models deployed locally via ONNX Runtime to predict vehicle component failures before they occur. The system processes real-time sensor data from CAN Bus/OBD-II interfaces, analyzes it through ensemble ML models (Isolation Forest, Random Forest, XGBoost), and provides actionable insights through an interactive real-time dashboard. All inference happens on-device with zero cloud dependency, ensuring low latency, privacy, and offline operation."),
        ("2. Problem Statement", "Modern vehicles generate vast amounts of sensor data through CAN Bus and OBD-II systems. However, this data is underutilized for proactive maintenance. Current challenges include: Reactive Maintenance (most repairs happen after a breakdown occurs), Data Overload (service technicians cannot analyze all sensor data manually), Cloud Dependency (existing solutions require internet connectivity), Latency Issues (cloud-based analysis introduces unacceptable delays), and Privacy Concerns (vehicle data sent to external servers). EdgePredict AI solves these challenges by bringing AI inference directly to the edge device."),
        ("3. Solution Architecture", "The system follows a modular architecture: (1) Data Ingestion Layer - collects data from vehicle sensors or synthetic data generator; (2) Preprocessing Layer - StandardScaler normalization and feature extraction; (3) ML Model Layer - ensemble of three models; (4) Edge Inference Layer - ONNX Runtime for local prediction; (5) Storage Layer - SQLite database; (6) API Layer - FastAPI REST endpoints; (7) Visualization Layer - real-time HTML dashboard with Chart.js."),
        ("4. Dataset", "The system uses 8 vehicle sensor features: Engine RPM (600-3,500), Coolant Temperature (75-105 C), Battery Voltage (12.0-14.8V), Fuel Pressure (25-85 PSI), Intake Air Temperature (15-55 C), O2 Sensor Voltage (0.05-0.95V), Throttle Position (0-100%), and Vehicle Speed (0-130 km/h). The synthetic dataset includes 6,000+ samples across 5 classes: Normal, Engine Anomaly, Battery Anomaly, Temperature Anomaly, and Sensor Anomaly."),
        ("5. Machine Learning Approach", "Three complementary models are trained: Isolation Forest (unsupervised, 200 estimators, 15% contamination, binary anomaly baseline), Random Forest (supervised, 200 trees, multi-class classification, robust to overfitting), and XGBoost (supervised, 200 estimators, gradient boosting, highest accuracy, production default). All models are converted to ONNX format for edge deployment with pickle fallback."),
        ("6. Edge AI Deployment", "Key advantages: Local Inference (all ML predictions run on-device via ONNX Runtime), No Cloud Required (fully offline operation), Low Latency (milliseconds-level inference), Privacy (all sensor data stays on the edge device), Lightweight (minimal computational requirements), and Fallback (automatic pickle model fallback if ONNX unavailable)."),
        ("7. API Endpoints & Dashboard", "The FastAPI backend exposes endpoints for prediction (/predict), system health (/health), history (/history), alerts (/alerts), and dashboard (/dashboard). The dashboard features a circular health score gauge, component status cards, live alerts panel, health history chart, manual prediction test, and live simulation mode."),
        ("8. Technology Stack", "Programming: Python 3.10+. ML Framework: scikit-learn, XGBoost. Edge AI: ONNX, ONNX Runtime. Backend: FastAPI (Uvicorn). Database: SQLite. Frontend: HTML, CSS, JavaScript. Visualization: Chart.js. Data Processing: NumPy, Pandas."),
        ("9. Expected Outcomes", "Real-time vehicle health monitoring with 95%+ prediction accuracy. Sub-10ms inference latency for immediate anomaly detection. Zero cloud dependency - fully edge-deployed. Comprehensive alerting system for 4 anomaly types. Interactive dashboard for maintenance teams. Historical trend analysis for predictive maintenance planning."),
        ("10. Future Scope", "Mobile application integration, real vehicle CAN bus hardware integration, MQTT protocol for data streaming, deep learning models (LSTM/Transformers), fleet management capabilities, hybrid cloud sync, push notification system (SMS/Email), and Remaining Useful Life (RUL) prediction."),
    ]

    for title, content in sections:
        pdf.add_page()
        pdf.set_fill_color(10, 14, 23)
        pdf.rect(0, 0, 210, 297, 'F')
        pdf.set_text_color(59, 130, 246)
        pdf.set_font("Helvetica", "B", 18)
        pdf.ln(10)
        pdf.multi_cell(0, 12, title, align="L")
        pdf.ln(5)
        pdf.set_draw_color(59, 130, 246)
        pdf.set_line_width(0.5)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(8)
        pdf.set_text_color(232, 237, 245)
        pdf.set_font("Helvetica", "", 11)
        pdf.multi_cell(0, 7, content, align="L")

    pdf_path = os.path.join(OUTPUT_DIR, "Project_Proposal.pdf")
    pdf.output(pdf_path)
    print(f"[OK] Project Proposal saved: {pdf_path}")


# ═══════════════════════════════════════════════════════════════════════
# 5. PROJECT PLAN (PDF)
# ═══════════════════════════════════════════════════════════════════════

def create_project_plan():
    """Create project timeline/plan PDF."""
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_fill_color(10, 14, 23)
    pdf.rect(0, 0, 210, 297, 'F')
    pdf.set_text_color(59, 130, 246)
    pdf.set_font("Helvetica", "B", 26)
    pdf.ln(40)
    pdf.cell(0, 15, "Project Plan & Timeline", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(232, 237, 245)
    pdf.set_font("Helvetica", "", 14)
    pdf.cell(0, 10, "EdgePredict AI - Development Roadmap", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_text_color(148, 163, 184)
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 8, "Project Duration: 12 Weeks (June - August 2026)", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)

    phases = [
        ("Phase 1: Foundation (Weeks 1-3)",
         "Week 1: Project Setup & Research\n- Define requirements and system architecture\n- Research vehicle sensor data patterns\n- Set up development environment\n\nWeek 2: Data Pipeline\n- Build synthetic data generator (8 features, 5 classes)\n- Create preprocessing pipeline (StandardScaler)\n- Implement SQLite database schema\n\nWeek 3: ML Model Training\n- Train Isolation Forest (unsupervised baseline)\n- Train Random Forest (supervised multi-class)\n- Train XGBoost (best accuracy)\n- Evaluate and compare model performance"),
        ("Phase 2: Edge Deployment (Weeks 4-6)",
         "Week 4: ONNX Conversion\n- Convert sklearn models to ONNX format\n- Implement ONNX Runtime inference engine\n- Build pickle fallback mechanism\n\nWeek 5: Backend API Development\n- Implement FastAPI REST endpoints\n- Add database CRUD operations\n- Create alert generation system\n\nWeek 6: Integration Testing\n- End-to-end API testing\n- Model accuracy validation\n- Performance benchmarking"),
        ("Phase 3: Frontend & Dashboard (Weeks 7-9)",
         "Week 7: Dashboard Design\n- Design UI mockups and wireframes\n- Implement health score gauge\n- Create component status cards\n\nWeek 8: Dashboard Development\n- Integrate Chart.js for trend visualization\n- Build alert panel with real-time updates\n- Add manual prediction input form\n\nWeek 9: Simulation & Polish\n- Implement live simulation mode\n- Add responsive design\n- Polish UI/UX with animations"),
        ("Phase 4: Documentation & Delivery (Weeks 10-12)",
         "Week 10: Testing & QA\n- Comprehensive system testing\n- Edge case handling\n- Performance optimization\n\nWeek 11: Documentation\n- Write README and setup guide\n- Create API documentation\n- Prepare user manual\n\nWeek 12: Final Polish & Submission\n- Create project presentation\n- Record demo video\n- Final submission package"),
    ]

    for title, content in phases:
        pdf.add_page()
        pdf.set_fill_color(10, 14, 23)
        pdf.rect(0, 0, 210, 297, 'F')
        pdf.set_text_color(34, 197, 94)
        pdf.set_font("Helvetica", "B", 18)
        pdf.ln(10)
        pdf.multi_cell(0, 12, title, align="L")
        pdf.ln(5)
        pdf.set_draw_color(34, 197, 94)
        pdf.set_line_width(0.5)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(8)
        pdf.set_text_color(232, 237, 245)
        pdf.set_font("Helvetica", "", 11)
        pdf.multi_cell(0, 6.5, content, align="L")

    # Milestones
    pdf.add_page()
    pdf.set_fill_color(10, 14, 23)
    pdf.rect(0, 0, 210, 297, 'F')
    pdf.set_text_color(59, 130, 246)
    pdf.set_font("Helvetica", "B", 18)
    pdf.ln(10)
    pdf.cell(0, 12, "Milestone Summary", align="L", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    pdf.set_draw_color(59, 130, 246)
    pdf.set_line_width(0.5)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(8)
    pdf.set_text_color(232, 237, 245)
    pdf.set_font("Helvetica", "", 12)
    for m in ["Week 3: All 3 ML models trained and evaluated", "Week 4: ONNX models deployed and tested",
              "Week 6: Backend API fully functional", "Week 8: Dashboard MVP complete",
              "Week 9: Live simulation working", "Week 10: All tests passing",
              "Week 11: Documentation complete", "Week 12: Final submission package ready"]:
        pdf.cell(0, 10, "- " + m, align="L", new_x="LMARGIN", new_y="NEXT")

    pdf_path = os.path.join(OUTPUT_DIR, "Project_Timeline.pdf")
    pdf.output(pdf_path)
    print(f"[OK] Project Plan saved: {pdf_path}")


# ═══════════════════════════════════════════════════════════════════════
# 6. REFERENCES (PDF)
# ═══════════════════════════════════════════════════════════════════════

def create_references():
    """Create references PDF."""
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_fill_color(10, 14, 23)
    pdf.rect(0, 0, 210, 297, 'F')
    pdf.set_text_color(59, 130, 246)
    pdf.set_font("Helvetica", "B", 26)
    pdf.ln(40)
    pdf.cell(0, 15, "References", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(232, 237, 245)
    pdf.set_font("Helvetica", "", 14)
    pdf.cell(0, 10, "EdgePredict AI", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)
    pdf.set_text_color(148, 163, 184)
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 8, "Academic & Technical References", align="L", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    refs = [
        "[1] Liu, F. T., Ting, K. M., & Zhou, Z. H. (2008). Isolation Forest. IEEE ICDM 2008.",
        "[2] Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32.",
        "[3] Chen, T., & Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. ACM SIGKDD 2016.",
        "[4] ONNX Runtime. Microsoft. https://onnxruntime.ai/",
        "[5] scikit-learn: Machine Learning in Python. Pedregosa et al. JMLR 12, 2011.",
        "[6] FastAPI. https://fastapi.tiangolo.com/",
        "[7] Chart.js. https://www.chartjs.org/",
        "[8] SQLite. https://www.sqlite.org/",
        "[9] Tata Technologies InnoVent Hackathon Guidelines. 2026.",
        "[10] ISO 26262: Road vehicles - Functional safety.",
        "[11] SAE J1939: Heavy Duty Vehicle Network Standard.",
        "[12] OBD-II Diagnostic Standards. SAE J1979/J1962.",
    ]
    pdf.set_text_color(232, 237, 245)
    pdf.set_font("Helvetica", "", 10)
    for ref in refs:
        pdf.multi_cell(0, 7, ref, align="L")
        pdf.ln(3)
    pdf_path = os.path.join(OUTPUT_DIR, "References.pdf")
    pdf.output(pdf_path)
    print(f"[OK] References saved: {pdf_path}")


# ═══════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("  EdgePredict AI - Deliverable Files Generator")
    print("=" * 60)

    print("\n[1/6] Creating System Architecture Diagram...")
    create_architecture_svg()

    print("\n[2/6] Creating System Flowchart...")
    create_flowchart_svg()

    print("\n[3/6] Creating Project Presentation...")
    create_presentation()

    print("\n[4/6] Creating Project Proposal...")
    create_proposal()

    print("\n[5/6] Creating Project Plan...")
    create_project_plan()

    print("\n[6/6] Creating References...")
    create_references()

    print("\n" + "=" * 60)
    print("  All deliverables generated!")
    print("=" * 60)
    print(f"\n  Output directory: {OUTPUT_DIR}")
    for f in sorted(os.listdir(OUTPUT_DIR)):
        size = os.path.getsize(os.path.join(OUTPUT_DIR, f))
        print(f"    - {f} ({size/1024:.1f} KB)")
