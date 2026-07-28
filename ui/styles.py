"""
ui/styles.py
Custom CSS injected into the Streamlit app for a premium dark,
glassmorphism, gradient-accent look (ChatGPT + Notion + Apple inspired).
"""

CUSTOM_CSS = """
<style>
:root {
    --bg-primary: #0b0d13;
    --bg-secondary: #12151d;
    --glass-bg: rgba(255, 255, 255, 0.05);
    --glass-border: rgba(255, 255, 255, 0.10);
    --accent-1: #7c5cff;
    --accent-2: #22d3ee;
    --accent-3: #f472b6;
    --text-primary: #f3f4f6;
    --text-secondary: #9aa0ab;
    --success: #34d399;
    --warning: #fbbf24;
    --danger: #f87171;
}

html, body, [class*="css"]  {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.stApp {
    background: radial-gradient(circle at 20% 0%, #171a24 0%, #0b0d13 45%, #08090d 100%);
    color: var(--text-primary);
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10121a 0%, #0b0d13 100%);
    border-right: 1px solid var(--glass-border);
}

.glass-card {
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    border-radius: 18px;
    padding: 18px 22px;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.35);
    margin-bottom: 16px;
}

.gradient-text {
    background: linear-gradient(90deg, var(--accent-1), var(--accent-2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

.metric-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    border-radius: 999px;
    padding: 6px 14px;
    font-size: 0.82rem;
    color: var(--text-secondary);
    margin-right: 8px;
}

.status-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    display: inline-block;
    margin-right: 6px;
}
.status-online { background: var(--success); box-shadow: 0 0 8px var(--success); }
.status-offline { background: var(--danger); box-shadow: 0 0 8px var(--danger); }
.status-warning { background: var(--warning); box-shadow: 0 0 8px var(--warning); }

.subtitle-box {
    background: linear-gradient(135deg, rgba(124,92,255,0.15), rgba(34,211,238,0.10));
    border: 1px solid var(--glass-border);
    border-radius: 20px;
    padding: 26px;
    text-align: center;
    font-weight: 700;
    letter-spacing: 0.5px;
    animation: fadeInUp 0.4s ease;
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

.history-row {
    border-bottom: 1px solid var(--glass-border);
    padding: 8px 0;
    font-size: 0.88rem;
    color: var(--text-secondary);
}

.sidebar-title {
    font-size: 1.15rem;
    font-weight: 800;
    padding: 6px 0 18px 0;
}

.section-header {
    font-size: 1.4rem;
    font-weight: 800;
    margin-bottom: 4px;
}

.section-sub {
    color: var(--text-secondary);
    margin-bottom: 18px;
}

hr {
    border-color: var(--glass-border) !important;
}

/* Buttons */
.stButton>button {
    border-radius: 12px;
    border: 1px solid var(--glass-border);
    background: linear-gradient(90deg, rgba(124,92,255,0.25), rgba(34,211,238,0.15));
    color: var(--text-primary);
    font-weight: 600;
}
.stButton>button:hover {
    border-color: var(--accent-2);
    color: var(--accent-2);
}
</style>
"""
