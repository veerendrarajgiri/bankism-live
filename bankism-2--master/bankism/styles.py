"""Sleek, responsive dark-fintech design system for BANKISM (desktop & mobile)."""

_THEME_TOKENS = {
    "bw": """
      --bg-app: #09090B;
      --bg-glow: radial-gradient(ellipse 80% 45% at 50% -10%, rgba(255, 255, 255, 0.055), transparent 70%);
      --bg-header: rgba(9, 9, 11, 0.86);
      --bg-sidebar: #0B0B0E;
      --bg-card: #111114;
      --bg-card-hover: #17171C;
      --bg-card-subtle: #0D0D10;
      --bg-input: #0D0D10;
      --border-subtle: rgba(255, 255, 255, 0.08);
      --border-strong: rgba(255, 255, 255, 0.20);
      --text-main: #FAFAFA;
      --text-secondary: #D4D4D8;
      --text-muted: #A1A1AA;
      --text-dim: #71717A;
      --accent: #FFFFFF;
      --accent-soft: rgba(255, 255, 255, 0.09);
      --accent-border: rgba(255, 255, 255, 0.26);
      --accent-glow: 0 4px 20px rgba(255, 255, 255, 0.07);
      --btn-primary-bg: #FFFFFF;
      --btn-primary-hover: #E4E4E7;
      --btn-primary-text: #09090B;
      --nav-active-bg: linear-gradient(90deg, rgba(255, 255, 255, 0.12) 0%, rgba(255, 255, 255, 0.03) 100%);
      --nav-active-bar: #FFFFFF;
      --ok-bg: #FFFFFF;
      --ok-text: #09090B;
      --ok-border: #FFFFFF;
      --err-bg: rgba(255, 255, 255, 0.06);
      --err-text: #FAFAFA;
      --err-border: rgba(255, 255, 255, 0.34);
      --warn-bg: rgba(255, 255, 255, 0.09);
      --warn-text: #E4E4E7;
      --warn-border: rgba(255, 255, 255, 0.22);
      --info-bg: rgba(255, 255, 255, 0.05);
      --info-text: #D4D4D8;
      --info-border: rgba(255, 255, 255, 0.14);
      --muted-bg: rgba(255, 255, 255, 0.04);
      --muted-text: #A1A1AA;
      --muted-border: rgba(255, 255, 255, 0.12);
      --status-ok-bg: rgba(255, 255, 255, 0.08);
      --status-ok-text: #FFFFFF;
      --status-ok-border: rgba(255, 255, 255, 0.32);
      --status-err-bg: rgba(255, 255, 255, 0.04);
      --status-err-text: #A1A1AA;
      --status-err-border: rgba(255, 255, 255, 0.22);
      --dot-ok: #FFFFFF;
      --dot-err: #71717A;
      --top-emerald: #FFFFFF;
      --top-blue: #A1A1AA;
      --top-amber: #71717A;
      --top-red: #52525B;
      --top-slate: #3F3F46;
    """,
    "cyber": """
      --bg-app: #070B14;
      --bg-glow: radial-gradient(ellipse 80% 45% at 50% -10%, rgba(16, 185, 129, 0.11), transparent 70%);
      --bg-header: rgba(7, 11, 20, 0.86);
      --bg-sidebar: #0A101E;
      --bg-card: #0F172A;
      --bg-card-hover: #142038;
      --bg-card-subtle: #0B1222;
      --bg-input: #0B1221;
      --border-subtle: rgba(148, 163, 184, 0.13);
      --border-strong: rgba(52, 211, 153, 0.34);
      --text-main: #F8FAFC;
      --text-secondary: #CBD5E1;
      --text-muted: #94A3B8;
      --text-dim: #64748B;
      --accent: #10B981;
      --accent-soft: rgba(16, 185, 129, 0.12);
      --accent-border: rgba(16, 185, 129, 0.34);
      --accent-glow: 0 4px 22px rgba(16, 185, 129, 0.15);
      --btn-primary-bg: #10B981;
      --btn-primary-hover: #059669;
      --btn-primary-text: #022C22;
      --nav-active-bg: linear-gradient(90deg, rgba(16, 185, 129, 0.18) 0%, rgba(16, 185, 129, 0.03) 100%);
      --nav-active-bar: #10B981;
      --ok-bg: rgba(16, 185, 129, 0.14);
      --ok-text: #34D399;
      --ok-border: rgba(16, 185, 129, 0.38);
      --err-bg: rgba(244, 63, 94, 0.14);
      --err-text: #FB7185;
      --err-border: rgba(244, 63, 94, 0.38);
      --warn-bg: rgba(245, 158, 11, 0.14);
      --warn-text: #FBBF24;
      --warn-border: rgba(245, 158, 11, 0.38);
      --info-bg: rgba(56, 189, 248, 0.14);
      --info-text: #38BDF8;
      --info-border: rgba(56, 189, 248, 0.38);
      --muted-bg: rgba(148, 163, 184, 0.10);
      --muted-text: #94A3B8;
      --muted-border: rgba(148, 163, 184, 0.20);
      --status-ok-bg: rgba(16, 185, 129, 0.12);
      --status-ok-text: #34D399;
      --status-ok-border: rgba(16, 185, 129, 0.35);
      --status-err-bg: rgba(244, 63, 94, 0.12);
      --status-err-text: #FB7185;
      --status-err-border: rgba(244, 63, 94, 0.35);
      --dot-ok: #10B981;
      --dot-err: #F43F5E;
      --top-emerald: #10B981;
      --top-blue: #38BDF8;
      --top-amber: #F59E0B;
      --top-red: #F43F5E;
      --top-slate: #475569;
    """,
}

_BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap');

:root {
  __TOKENS__
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
}

/* Preserve Streamlit Material icon glyphs while setting clean Inter typography */
.stApp,
.stApp p,
.stApp li,
.stApp label,
.stApp input,
.stApp textarea,
.stApp select,
.stApp button,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
}
[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-icons {
  font-family: "Material Symbols Rounded" !important;
}

/* Base Canvas */
.stApp {
  background-color: var(--bg-app) !important;
  background-image: var(--bg-glow) !important;
  background-attachment: fixed !important;
  color: var(--text-main) !important;
  overflow-x: hidden !important;
}

/* ---------------------------------------------------------------------------
   HIDE STREAMLIT CHROME / RIGHT TOOLBAR CLUTTER (KEEP SIDEBAR TOGGLE!)
   --------------------------------------------------------------------------- */
[data-testid="stToolbarActions"],
[data-testid="stHeaderActionElements"],
[data-testid="stAppDeployButton"],
.stAppDeployButton,
[data-testid="stMainMenu"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
#MainMenu,
footer {
  display: none !important;
  visibility: hidden !important;
}

header[data-testid="stHeader"],
[data-testid="stAppHeader"] {
  background: transparent !important;
  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
  border-bottom: none !important;
  box-shadow: none !important;
  height: 3.5rem !important;
  pointer-events: none !important;
}

header[data-testid="stHeader"] [data-testid="stToolbar"],
header[data-testid="stHeader"] [data-testid="stAppToolbar"] {
  background: transparent !important;
  pointer-events: none !important;
}

/* Proper, always-available Expand Sidebar ("Menu") button */
[data-testid="stExpandSidebarButton"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapsedControl"] button {
  pointer-events: auto !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  width: auto !important;
  min-width: 44px !important;
  height: 38px !important;
  padding: 0 13px 0 9px !important;
  gap: 6px !important;
  color: var(--text-main) !important;
  background: var(--bg-card) !important;
  border: 1px solid var(--border-strong) !important;
  border-radius: 10px !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.55) !important;
  transition: background 0.16s ease, border-color 0.16s ease, transform 0.16s ease !important;
}

[data-testid="stExpandSidebarButton"]:hover,
[data-testid="stSidebarCollapsedControl"] button:hover {
  background: var(--bg-card-hover) !important;
  border-color: var(--accent) !important;
  transform: translateY(-1px);
}

[data-testid="stExpandSidebarButton"]::after,
[data-testid="stSidebarCollapsedControl"] button::after {
  content: "Menu";
  font-family: 'Inter', sans-serif;
  font-size: 0.82rem;
  font-weight: 650;
  letter-spacing: 0.02em;
  color: var(--text-main);
}

/* Always-visible Collapse Sidebar ("<<") button inside sidebar */
[data-testid="stSidebarCollapseButton"] {
  opacity: 1 !important;
  visibility: visible !important;
  display: inline-flex !important;
}

[data-testid="stSidebarCollapseButton"] button {
  color: var(--text-muted) !important;
  background: var(--bg-card) !important;
  border: 1px solid var(--border-subtle) !important;
  border-radius: 8px !important;
  opacity: 1 !important;
  transition: all 0.15s ease !important;
}

[data-testid="stSidebarCollapseButton"] button:hover {
  color: var(--text-main) !important;
  border-color: var(--border-strong) !important;
  background: var(--bg-card-hover) !important;
}

/* Main Container — smoothly centers when sidebar closes */
section[data-testid="stMain"] {
  transition: margin 0.25s cubic-bezier(0.22, 1, 0.36, 1), width 0.25s cubic-bezier(0.22, 1, 0.36, 1) !important;
}

.block-container,
[data-testid="stMainBlockContainer"] {
  padding-top: 3.4rem !important;
  padding-bottom: 3rem !important;
  padding-left: 2rem !important;
  padding-right: 2rem !important;
  max-width: 1180px !important;
  width: 100% !important;
  margin-left: auto !important;
  margin-right: auto !important;
  transition: max-width 0.25s cubic-bezier(0.22, 1, 0.36, 1), padding 0.25s ease !important;
}

@media (min-width: 769px) {
  [data-testid="stAppViewContainer"]:has(section[data-testid="stSidebar"][aria-expanded="true"]) .block-container,
  [data-testid="stAppViewContainer"]:has(section[data-testid="stSidebar"][aria-expanded="true"]) [data-testid="stMainBlockContainer"] {
    padding-top: 1.65rem !important;
  }
}

[data-testid="stBottomBlockContainer"] {
  max-width: 1180px !important;
  margin-left: auto !important;
  margin-right: auto !important;
}

/* ---------------------------------------------------------------------------
   SLEEK SIDEBAR & LEFT NAVIGATION RAIL
   --------------------------------------------------------------------------- */
section[data-testid="stSidebar"] {
  background: var(--bg-sidebar) !important;
  border-right: 1px solid var(--border-subtle) !important;
  transition: width 0.25s cubic-bezier(0.22, 1, 0.36, 1), min-width 0.25s cubic-bezier(0.22, 1, 0.36, 1), transform 0.25s cubic-bezier(0.22, 1, 0.36, 1) !important;
}

section[data-testid="stSidebar"][aria-expanded="false"] {
  width: 0 !important;
  min-width: 0 !important;
  max-width: 0 !important;
  border-right: none !important;
  overflow: hidden !important;
}

@media (min-width: 769px) {
  section[data-testid="stSidebar"][aria-expanded="true"] {
    width: 288px !important;
    min-width: 276px !important;
    max-width: 296px !important;
  }
}

section[data-testid="stSidebar"] > div:first-child {
  padding-top: 0.75rem !important;
  padding-left: 0.85rem !important;
  padding-right: 0.85rem !important;
  padding-bottom: 1.25rem !important;
}

section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] {
  padding-top: 0.25rem !important;
  padding-bottom: 0.25rem !important;
  min-height: 2rem !important;
}

section[data-testid="stSidebar"] hr {
  margin: 0.65rem 0 !important;
  border-color: var(--border-subtle) !important;
}

.bk-sidebar-brand {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.55rem;
  padding: 0.55rem 0.7rem;
  margin-bottom: 0.75rem;
  border-radius: var(--radius-md);
  background: var(--bg-card);
  border: 1px solid var(--border-subtle);
}

.bk-brand-left {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  min-width: 0;
}

.bk-brand-icon {
  width: 34px;
  height: 34px;
  border-radius: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  font-size: 1rem;
  flex-shrink: 0;
}

.bk-brand-name {
  font-size: 0.96rem;
  font-weight: 800;
  letter-spacing: 0.1em;
  color: var(--text-main);
  line-height: 1.15;
}

.bk-brand-sub {
  font-size: 0.64rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--text-dim);
  margin-top: 2px;
  white-space: nowrap;
}

.bk-nav-section-label {
  font-size: 0.66rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--text-dim);
  padding: 0 0.35rem;
  margin: 0 0 0.35rem 0;
}

/* Keep collapsed radio widget label hidden in Streamlit 1.40 - 1.65+ */
section[data-testid="stSidebar"] div[data-testid="stRadio"] > label[data-testid="stWidgetLabel"] {
  display: none !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"],
section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] {
  gap: 0.25rem !important;
}

/* Hide radio circle in both React Aria (stRadioOption > div > div:first-child) and BaseWeb */
section[data-testid="stSidebar"] [data-testid="stRadioOption"] > div:has([data-testid="stMarkdownContainer"]) > div:first-child,
section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label:not(:has([data-testid="stRadioOption"])) > div:first-child:not(:has([data-testid="stMarkdownContainer"])) {
  display: none !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label,
section[data-testid="stSidebar"] [data-testid="stRadioOption"] {
  position: relative !important;
  display: flex !important;
  align-items: center !important;
  width: 100% !important;
  min-height: 40px !important;
  padding: 8px 12px !important;
  margin: 0 !important;
  border-radius: 10px !important;
  cursor: pointer !important;
  border: 1px solid transparent !important;
  background: transparent !important;
  transition: background 0.15s ease, border-color 0.15s ease, color 0.15s ease, box-shadow 0.15s ease !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label,
section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label p,
section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label span,
section[data-testid="stSidebar"] [data-testid="stRadioOption"] p,
section[data-testid="stSidebar"] [data-testid="stRadioOption"] span {
  font-size: 0.89rem !important;
  font-weight: 550 !important;
  letter-spacing: 0.01em !important;
  line-height: 1.3 !important;
  color: var(--text-muted) !important;
  margin: 0 !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label:hover,
section[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover {
  background: var(--accent-soft) !important;
  border-color: var(--border-subtle) !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label:hover p,
section[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover p {
  color: var(--text-main) !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label:has(input:checked),
section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label[data-checked="true"],
section[data-testid="stSidebar"] [data-testid="stRadioOption"]:has(input:checked),
section[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] {
  background: var(--nav-active-bg) !important;
  border: 1px solid var(--accent-border) !important;
  box-shadow: var(--accent-glow) !important;
}

section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label:has(input:checked)::before,
section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label[data-checked="true"]::before,
section[data-testid="stSidebar"] [data-testid="stRadioOption"]:has(input:checked)::before,
section[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"]::before {
  content: "";
  position: absolute;
  left: 0;
  top: 7px;
  bottom: 7px;
  width: 3px;
  border-radius: 0 3px 3px 0;
  background: var(--nav-active-bar);
}

section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label:has(input:checked) p,
section[data-testid="stSidebar"] div[data-testid="stRadioGroup"] label[data-checked="true"] p,
section[data-testid="stSidebar"] [data-testid="stRadioOption"]:has(input:checked) p,
section[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] p {
  color: var(--text-main) !important;
  font-weight: 700 !important;
}

/* Sidebar Vault Mini-Card */
.bk-vault-card {
  background: linear-gradient(180deg, var(--bg-card-hover) 0%, var(--bg-card) 100%);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 11px 13px;
  margin: 0.65rem 0;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
}

.bk-vault-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
}

.bk-vault-holder {
  font-size: 0.86rem;
  font-weight: 700;
  color: var(--text-main);
}

.bk-vault-acct {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.68rem;
  color: var(--text-dim);
  margin-top: 1px;
}

.bk-vault-metrics {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.55rem;
  margin-top: 0.7rem;
  padding-top: 0.65rem;
  border-top: 1px solid var(--border-subtle);
}

.bk-vault-m-label {
  font-size: 0.62rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--text-dim);
  font-weight: 600;
}

.bk-vault-m-val {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--text-main);
  font-variant-numeric: tabular-nums;
  margin-top: 2px;
}

.bk-engine-pills {
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  padding: 0.55rem 0.7rem;
  background: var(--bg-card-subtle);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  margin: 0.5rem 0;
}

.bk-engine-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.72rem;
  color: var(--text-muted);
}

.bk-engine-val {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.68rem;
  font-weight: 700;
  color: var(--text-main);
}

/* ---------------------------------------------------------------------------
   TOP WORKSPACE HEADER & DISCLAIMER
   --------------------------------------------------------------------------- */
.bk-topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.75rem;
  padding-bottom: 0.85rem;
  border-bottom: 1px solid var(--border-subtle);
  margin-bottom: 0.85rem;
}

.bk-title {
  font-size: clamp(1.3rem, 2.3vw, 1.8rem);
  font-weight: 800;
  letter-spacing: 0.12em;
  color: var(--text-main);
  text-transform: uppercase;
  display: flex;
  align-items: center;
  gap: 0.55rem;
  line-height: 1.15;
}

.bk-sub {
  color: var(--text-dim);
  font-size: 0.74rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-top: 3px;
}

.bk-topbar-right {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.bk-balance-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.34rem 0.82rem;
  border-radius: 999px;
  background: var(--bg-card);
  border: 1px solid var(--border-subtle);
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--text-main);
  font-variant-numeric: tabular-nums;
}

.bk-demo-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  border: 1px solid var(--border-subtle);
  color: var(--text-muted);
  background: var(--bg-card);
  padding: 0.34rem 0.8rem;
  border-radius: 999px;
  font-weight: 700;
  font-size: 0.68rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

.bk-banner {
  background: var(--bg-card-subtle);
  border: 1px solid var(--border-subtle);
  border-left: 3px solid var(--accent);
  border-radius: var(--radius-sm);
  padding: 0.58rem 0.95rem;
  color: var(--text-muted);
  font-size: 0.8rem;
  line-height: 1.45;
  margin-bottom: 1.1rem;
}

.bk-banner b {
  color: var(--text-main);
}

/* ---------------------------------------------------------------------------
   BENTO KPI GRID, EMPTY STATES & CARDS
   --------------------------------------------------------------------------- */
.bk-kpi-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.85rem;
  margin-bottom: 1.25rem;
}

.bk-card {
  background: linear-gradient(180deg, var(--bg-card-hover) 0%, var(--bg-card) 100%);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 16px 18px;
  margin-bottom: 0;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
  transition: transform 0.18s ease, border-color 0.18s ease, background 0.18s ease;
  min-width: 0;
}

.bk-card:hover {
  border-color: var(--border-strong);
  transform: translateY(-1px);
}

.bk-card .label {
  font-size: 0.7rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--text-muted);
  font-weight: 600;
}

.bk-card .value {
  font-size: clamp(1.3rem, 2.2vw, 1.85rem);
  font-weight: 800;
  color: var(--text-main);
  line-height: 1.2;
  margin: 7px 0 5px 0;
  letter-spacing: -0.025em;
  font-variant-numeric: tabular-nums;
  word-break: break-word;
}

.bk-card .hint {
  font-size: 0.76rem;
  color: var(--text-dim);
  line-height: 1.35;
}

.acc-emerald { border-top: 2px solid var(--top-emerald) !important; }
.acc-blue { border-top: 2px solid var(--top-blue) !important; }
.acc-amber { border-top: 2px solid var(--top-amber) !important; }
.acc-red { border-top: 2px solid var(--top-red) !important; }
.acc-slate { border-top: 2px solid var(--top-slate) !important; }

.bk-empty-card {
  background: var(--bg-card);
  border: 1px dashed var(--border-strong);
  border-radius: var(--radius-md);
  padding: 16px 18px;
}

.bk-empty-title {
  font-size: 0.92rem;
  font-weight: 700;
  color: var(--text-main);
  margin-bottom: 0.5rem;
}

.bk-empty-steps {
  margin: 0;
  padding-left: 1.1rem;
  color: var(--text-muted);
  font-size: 0.82rem;
  line-height: 1.6;
}

.bk-empty-steps b {
  color: var(--text-main);
}

/* ---------------------------------------------------------------------------
   SECTION HEADERS, STATUS PILLS & BADGES
   --------------------------------------------------------------------------- */
.bk-section-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-bottom: 1rem;
}

.bk-section-title {
  font-size: clamp(1.15rem, 1.8vw, 1.45rem);
  font-weight: 750;
  letter-spacing: -0.015em;
  color: var(--text-main);
}

.bk-section-sub {
  font-size: 0.84rem;
  color: var(--text-muted);
  margin-top: 2px;
}

.bk-hint-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
  background: var(--bg-card);
  border: 1px solid var(--border-subtle);
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.72rem;
  color: var(--text-muted);
}

.bk-hint-pill b {
  color: var(--text-main);
}

.status-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.34rem 0.9rem;
  border-radius: 999px;
  font-weight: 700;
  font-size: 0.74rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.status-protected {
  background: var(--status-ok-bg);
  color: var(--status-ok-text);
  border: 1px solid var(--status-ok-border);
}

.status-locked {
  background: var(--status-err-bg);
  color: var(--status-err-text);
  border: 1px solid var(--status-err-border);
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  display: inline-block;
  animation: bkPulse 2s infinite;
}

.dot-emerald { background: var(--dot-ok); }
.dot-red { background: var(--dot-err); }

@keyframes bkPulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.55; transform: scale(0.85); }
}

.bk-badge {
  display: inline-flex;
  align-items: center;
  padding: 0.2rem 0.62rem;
  border-radius: 999px;
  font-family: 'JetBrains Mono', monospace;
  font-weight: 700;
  font-size: 0.68rem;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-right: 0.35rem;
  margin-bottom: 0.2rem;
}

.b-emerald { background: var(--ok-bg); color: var(--ok-text); border: 1px solid var(--ok-border); }
.b-red { background: var(--err-bg); color: var(--err-text); border: 1px solid var(--err-border); }
.b-amber { background: var(--warn-bg); color: var(--warn-text); border: 1px solid var(--warn-border); }
.b-blue { background: var(--info-bg); color: var(--info-text); border: 1px solid var(--info-border); }
.b-muted { background: var(--muted-bg); color: var(--muted-text); border: 1px solid var(--muted-border); }

/* ---------------------------------------------------------------------------
   LOG FEED, VERDICTS & SAFETY GATE SHEET
   --------------------------------------------------------------------------- */
.bk-log-card,
.bk-verdict {
  background: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 13px 15px;
  margin-bottom: 0.6rem;
  animation: slideInFade 0.2s ease-out;
  transition: border-color 0.16s ease, background 0.16s ease;
}

.bk-log-card:hover {
  border-color: var(--border-strong);
  background: var(--bg-card-hover);
}

.safety-gate-card {
  background: linear-gradient(180deg, var(--bg-card-hover) 0%, var(--bg-card) 100%);
  border: 1px solid var(--border-strong);
  border-left: 4px solid var(--accent);
  border-radius: var(--radius-lg);
  padding: 20px 22px;
  margin: 1rem 0;
  box-shadow: var(--accent-glow);
}

.gate-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.26rem 0.78rem;
  border-radius: 999px;
  font-family: 'JetBrains Mono', monospace;
  font-weight: 700;
  font-size: 0.7rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.gate-pending {
  background: var(--warn-bg);
  color: var(--warn-text);
  border: 1px solid var(--warn-border);
}

.gate-grid {
  margin-top: 1rem;
  border-top: 1px solid var(--border-subtle);
}

.gate-row {
  display: grid;
  grid-template-columns: 200px minmax(0, 1fr);
  gap: 0.75rem;
  padding: 9px 0;
  border-bottom: 1px solid var(--border-subtle);
  align-items: baseline;
}

.gate-row:last-child {
  border-bottom: none;
}

.gate-k {
  font-size: 0.78rem;
  color: var(--text-muted);
  font-weight: 500;
}

.gate-v {
  font-size: 0.9rem;
  color: var(--text-main);
  font-weight: 600;
  word-break: break-word;
  font-variant-numeric: tabular-nums;
}

.bk-stat-strip {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.75rem;
  margin-bottom: 1rem;
}

.bk-stat-pill {
  background: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 0.75rem 1rem;
}

.bk-stat-pill .k {
  font-size: 0.68rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--text-dim);
  font-weight: 600;
}

.bk-stat-pill .v {
  font-family: 'JetBrains Mono', monospace;
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--text-main);
  margin-top: 2px;
  font-variant-numeric: tabular-nums;
}

/* ---------------------------------------------------------------------------
   STREAMLIT NATIVE WIDGET POLISH (BUTTONS, FORMS, RADIOS, INPUTS, CHAT)
   --------------------------------------------------------------------------- */
button[kind="primary"],
.stButton > button[kind="primary"],
.stFormSubmitButton > button[kind="primary"] {
  background-color: var(--btn-primary-bg) !important;
  color: var(--btn-primary-text) !important;
  border: 1px solid var(--btn-primary-bg) !important;
  font-weight: 700 !important;
  border-radius: 10px !important;
  min-height: 42px !important;
  transition: all 0.16s ease !important;
}

button[kind="primary"]:hover,
.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button[kind="primary"]:hover {
  background-color: var(--btn-primary-hover) !important;
  border-color: var(--btn-primary-hover) !important;
  transform: translateY(-1px);
}

button[kind="secondary"],
.stButton > button:not([kind="primary"]),
.stFormSubmitButton > button:not([kind="primary"]) {
  background-color: var(--bg-card) !important;
  color: var(--text-secondary) !important;
  border: 1px solid var(--border-subtle) !important;
  font-weight: 600 !important;
  border-radius: 10px !important;
  min-height: 40px !important;
  transition: all 0.16s ease !important;
}

button[kind="secondary"]:hover,
.stButton > button:not([kind="primary"]):hover,
.stFormSubmitButton > button:not([kind="primary"]):hover {
  background-color: var(--bg-card-hover) !important;
  border-color: var(--border-strong) !important;
  color: var(--text-main) !important;
}

/* Form Container */
div[data-testid="stForm"] {
  background: var(--bg-card) !important;
  border: 1px solid var(--border-subtle) !important;
  border-radius: var(--radius-lg) !important;
  padding: 1.25rem !important;
}

/* Inputs & Selectboxes */
div[data-baseweb="input"],
div[data-baseweb="select"] > div {
  background-color: var(--bg-input) !important;
  border-color: var(--border-subtle) !important;
  border-radius: 10px !important;
}

div[data-baseweb="input"]:focus-within,
div[data-baseweb="select"] > div:focus-within {
  border-color: var(--accent) !important;
  box-shadow: 0 0 0 1px var(--accent-border) !important;
}

input, textarea {
  color: var(--text-main) !important;
}

/* Horizontal Radios Outside Sidebar -> Segmented Pill Tabs */
section[data-testid="stMain"] div[data-testid="stRadio"] div[role="radiogroup"],
section[data-testid="stMain"] div[data-testid="stRadioGroup"] {
  gap: 0.5rem !important;
  flex-wrap: wrap !important;
}

section[data-testid="stMain"] div[data-testid="stRadioGroup"] label,
section[data-testid="stMain"] [data-testid="stRadioOption"] {
  background: var(--bg-card) !important;
  border: 1px solid var(--border-subtle) !important;
  border-radius: 999px !important;
  padding: 0.42rem 0.95rem !important;
  min-height: 38px !important;
  display: inline-flex !important;
  align-items: center !important;
  transition: all 0.15s ease !important;
}

section[data-testid="stMain"] div[data-testid="stRadioGroup"] label p,
section[data-testid="stMain"] [data-testid="stRadioOption"] p {
  color: var(--text-muted) !important;
  font-size: 0.86rem !important;
  font-weight: 600 !important;
  margin: 0 !important;
}

section[data-testid="stMain"] div[data-testid="stRadioGroup"] label:has(input:checked),
section[data-testid="stMain"] div[data-testid="stRadioGroup"] label[data-checked="true"],
section[data-testid="stMain"] [data-testid="stRadioOption"]:has(input:checked),
section[data-testid="stMain"] [data-testid="stRadioOption"][data-selected="true"] {
  background: var(--accent-soft) !important;
  border-color: var(--accent-border) !important;
}

section[data-testid="stMain"] div[data-testid="stRadioGroup"] label:has(input:checked) p,
section[data-testid="stMain"] [data-testid="stRadioOption"]:has(input:checked) p {
  color: var(--text-main) !important;
}

/* Expanders */
details {
  border: 1px solid var(--border-subtle) !important;
  border-radius: var(--radius-md) !important;
  background-color: var(--bg-card-subtle) !important;
  margin-bottom: 0.5rem !important;
}

summary {
  color: var(--text-secondary) !important;
  font-weight: 600 !important;
  font-size: 0.86rem !important;
}

summary:hover {
  color: var(--text-main) !important;
}

/* DataFrames */
[data-testid="stDataFrame"] {
  width: 100% !important;
  max-width: 100% !important;
  border: 1px solid var(--border-subtle) !important;
  border-radius: var(--radius-md) !important;
  overflow-x: auto !important;
}

/* Chat Messages & Chat Input */
div[data-testid="stChatMessage"] {
  background: var(--bg-card) !important;
  border: 1px solid var(--border-subtle) !important;
  border-radius: var(--radius-md) !important;
  padding: 0.9rem 1rem !important;
  margin-bottom: 0.65rem !important;
}

div[data-testid="stChatInput"] {
  border-radius: 14px !important;
}

div[data-testid="stChatInput"] > div {
  background: var(--bg-card) !important;
  border: 1px solid var(--border-strong) !important;
  border-radius: 14px !important;
}

@keyframes slideInFade {
  from { opacity: 0; transform: translateY(4px); }
  to { opacity: 1; transform: translateY(0); }
}

/* ---------------------------------------------------------------------------
   TABLET & MOBILE RESPONSIVE BREAKPOINTS
   --------------------------------------------------------------------------- */
@media (max-width: 960px) {
  .bk-kpi-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.7rem;
  }
}

@media (max-width: 768px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding-top: 3.6rem !important;
    padding-bottom: 2.5rem !important;
    padding-left: 0.85rem !important;
    padding-right: 0.85rem !important;
  }

  section[data-testid="stSidebar"][aria-expanded="true"] {
    width: min(85vw, 310px) !important;
    max-width: 85vw !important;
    min-width: 0 !important;
    box-shadow: 16px 0 48px rgba(0, 0, 0, 0.85) !important;
  }

  section[data-testid="stSidebar"][aria-expanded="false"] {
    width: 0 !important;
    min-width: 0 !important;
  }

  .bk-topbar {
    gap: 0.5rem;
    padding-bottom: 0.65rem;
    margin-bottom: 0.65rem;
  }

  .bk-title {
    font-size: 1.25rem;
    letter-spacing: 0.08em;
  }

  .bk-sub {
    font-size: 0.66rem;
  }

  .bk-card {
    padding: 13px 14px;
  }

  .safety-gate-card {
    padding: 15px 15px;
    border-radius: var(--radius-md);
  }

  .gate-row {
    grid-template-columns: 1fr;
    gap: 2px;
    padding: 8px 0;
  }

  div[data-testid="stForm"] {
    padding: 0.95rem !important;
  }

  /* Touch-friendly controls & prevent iOS auto-zoom on input focus */
  input, textarea, select {
    font-size: 16px !important;
  }

  button,
  .stButton > button,
  .stFormSubmitButton > button {
    min-height: 44px !important;
    width: 100% !important;
  }
}

@media (max-width: 480px) {
  .bk-stat-strip {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 360px) {
  .bk-kpi-grid {
    grid-template-columns: 1fr;
  }
}
"""


def get_theme_css(theme: str) -> str:
    """Return complete stylesheet for the active theme ('bw' or 'cyber')."""
    tokens = _THEME_TOKENS["bw" if theme == "bw" else "cyber"]
    return f"<style>\n{_BASE_CSS.replace('__TOKENS__', tokens)}\n</style>"
