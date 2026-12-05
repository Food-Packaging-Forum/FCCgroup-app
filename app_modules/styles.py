"""Styling and top-level page chrome."""

import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from utils import _svg_as_data_uri


GLOBAL_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&family=Poppins:wght@600;700;800&display=swap');

    :root {
        --fpf-blue: #255aa7;
        --fpf-dark-blue: #2c3e61;
        --fpf-soft-blue: #d9e7f8;
        --fpf-light-gray: #eef1f5;
        --fpf-border: #cfd8e3;
        --fpf-text: #1f2a37;
        --fpf-muted: #556070;
        --fpf-gradient: #255aa7;
        --fpf-shadow: 0 6px 16px rgba(37, 90, 167, 0.28);
        --fpf-shadow-strong: 0 8px 18px rgba(37, 90, 167, 0.36);
    }

    html, body, [class*="css"] {
        font-family: 'Open Sans', 'Segoe UI', sans-serif;
        color: var(--fpf-text);
    }

    h1, h2, h3, h4, h5, h6,
    .highlight {
        font-family: 'Poppins', 'Segoe UI', sans-serif;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    .main-header {
        font-size: 2.8rem;
        font-weight: 700;
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        text-align: center;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.6rem;
        margin-bottom: 0.5rem;
        padding: 1rem 0;
    }

    .main-header img {
        height: 60px;
        width: auto;
        display: inline-block;
    }

    .main-header .highlight {
        background: var(--fpf-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .subtitle {
        text-align: center;
        font-size: 1.1rem;
        color: #000000;
        margin-bottom: 1rem;
    }

    .st-key-start_analysis_button button {
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
        border-radius: 12px;
        min-height: 3rem;
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        font-weight: 700;
        letter-spacing: 0.01em;
        box-shadow: 0 10px 24px rgba(37, 90, 167, 0.34);
    }

    .st-key-start_analysis_button button:not(:disabled):hover {
        transform: scale(1.03);
        box-shadow: 0 12px 28px rgba(37, 90, 167, 0.42);
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
    }

    .st-key-start_analysis_button button:disabled {
        cursor: not-allowed;
        pointer-events: auto;
    }

    /* Unblock Streamlit's inner container chain so full-width elements can escape.
       stMain is intentionally excluded — it is the scroll container. */
    .block-container,
    div[data-testid="stVerticalBlock"],
    div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="element-container"],
    div[data-testid="stMarkdownContainer"] {
        overflow: visible !important;
    }

    .section-gradient-divider {
        position: relative;
        left: 50%;
        transform: translateX(-50%);
        width: 100vw;
        height: 4rem;
        background: linear-gradient(to bottom, transparent 0%, #F8F8F8 100%);
        margin: 0.5rem 0 4rem 0;
        pointer-events: none;
        display: block;
    }

    .metric-cards-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
        gap: 1rem;
        margin-bottom: 1rem;
    }

    @media (max-width: 640px) {
        .metric-cards-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    .metric-cards-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
        gap: 1rem;
        margin-bottom: 1rem;
    }

    @media (max-width: 640px) {
        .metric-cards-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    .metric-card {
        background: var(--secondary-background-color);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.15);
        transition: all 0.3s ease;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }

    .metric-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
    }

    .metric-card-label {
        color: var(--fpf-muted);
    }

    .metric-card-icon {
        font-size: 1.5rem;
        margin-bottom: 0.35rem;
    }

    .metric-card-value {
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: var(--fpf-dark-blue);
        margin-bottom: 0.2rem;
    }

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .streamlit-expanderHeader {
        background-color: rgba(0, 0, 0, 0.03);
        border-radius: 10px;
        font-weight: 600;
    }

    hr {
        margin: 2rem 0;
        border: none;
        height: 1px;
        background: linear-gradient(to right, transparent, #e5e7eb, transparent);
    }

    .workflow-section-title {
        font-size: 2.8rem;
        font-weight: 700;
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        margin: 2rem 0 2.5rem 0;
        padding: 1rem 0;
        margin: 0.5rem 0 0rem 0;
    }

    .workflow-section-title .highlight {
        background: var(--fpf-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .workflow-subsection-title {
        font-size: 1.8rem;
        font-weight: 700;
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        margin: 2.5rem 0 2rem 0;
        padding: 0.5rem 0;
    }

    .workflow-subsection-title .highlight {
        background: var(--fpf-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .st-key-download_csv_button button,
    .st-key-download_excel_button button {
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease !important;
    }

    [class*="st-key-wf_tab_"] button {
        transition: all 0.3s ease !important;
    }

    .st-key-new_analysis_manual_button button:hover,
    .st-key-new_analysis_upload_button button:hover,
    .st-key-clear_data_results_button button:hover,
    .st-key-download_csv_button button:hover,
    .st-key-download_excel_button button:hover {
        transform: scale(1.03);
        box-shadow: var(--fpf-shadow);
        background: var(--background-color);
    }

    section[data-testid="stSidebar"] { display: none !important; }
    [data-testid="collapsedControl"] { display: none !important; }

    .st-key-sample_data_button button {
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
        border-radius: 12px;
        min-height: 2.6rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        box-shadow: var(--fpf-shadow);
    }

    .st-key-sample_data_button button:hover {
        transform: scale(1.03);
        box-shadow: var(--fpf-shadow-strong);
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
    }

    .st-key-sample_data_button button:focus-visible {
        outline: 3px solid rgba(37, 90, 167, 0.35);
        outline-offset: 1px;
    }

    .st-key-grouping_config_panel {
        background: rgba(37, 90, 167, 0.06);
        border: 1px solid var(--fpf-border);
        border-radius: 12px;
        padding: 0.75rem 1.25rem 0.5rem;
        margin: 0 0 1.25rem 0;
    }

    /* Selected chemical: structure image and details cards, styled like .metric-card */
    /* Grid cells share the row height, so both cards are always equally tall. */
    .structure-panel {
        display: grid;
        grid-template-columns: 1fr 1fr;
        align-items: stretch;
        gap: 1rem;
        margin-bottom: 1rem;
    }

    @media (max-width: 768px) {
        .structure-panel {
            grid-template-columns: 1fr;
        }
    }

    .structure-card {
        background: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        box-sizing: border-box;
    }

    .structure-image-card {
        padding: 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .structure-image {
        width: 100%;
        height: auto;
        max-width: 420px;
    }

    .structure-details-card {
        padding: 1.25rem 1.5rem;
        display: flex;
        flex-direction: column;
        gap: 0.85rem;
    }

    .structure-details-label {
        font-size: 0.95rem;
        font-weight: 700;
        color: var(--fpf-blue);
        margin-bottom: 0.15rem;
    }

    .structure-details-value {
        font-size: 0.95rem;
        line-height: 1.45;
        overflow-wrap: anywhere;
    }

    .structure-details-smiles {
        word-break: break-all;
    }

    .structure-details-chip {
        display: inline-block;
        background: var(--fpf-soft-blue);
        color: var(--fpf-dark-blue);
        border-radius: 999px;
        padding: 0.15rem 0.65rem;
        margin: 0 0.35rem 0.35rem 0;
        font-size: 0.85rem;
        font-weight: 600;
    }

    /* Full-width blue footer band — breaks out of the centered container
       using the same 100vw technique as .section-gradient-divider */
    .footer-band {
        position: relative;
        left: 50%;
        transform: translateX(-50%);
        width: 100vw;
        background: var(--fpf-blue);
        margin: 4rem 0 0 0;
        padding: 2.5rem 1.5rem 2rem 1.5rem;
        box-sizing: border-box;
    }

    .footer-band-inner {
        max-width: 1200px;
        margin: 0 auto;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 2rem;
    }

    /* Feedback widget */
    .feedback-widget {
        text-align: center;
    }

    .feedback-widget-title {
        font-size: 1rem;
        font-weight: 700;
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        color: #ffffff;
        margin-bottom: 1rem;
    }

    .feedback-btn-row {
        display: flex;
        align-items: stretch;
        justify-content: center;
        gap: 0.75rem;
        flex-wrap: wrap;
    }

    .feedback-btn,
    .feedback-btn:link,
    .feedback-btn:visited {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.6rem 1.1rem;
        background: rgba(255, 255, 255, 0.12);
        color: #ffffff !important;
        border: 2px solid rgba(255, 255, 255, 0.7);
        border-radius: 12px;
        font-weight: 600;
        font-size: 0.9rem;
        font-family: 'Open Sans', 'Segoe UI', sans-serif;
        text-decoration: none !important;
        transition: all 0.25s ease;
        cursor: pointer;
    }

    .feedback-btn span {
        color: #ffffff !important;
    }

    .feedback-btn:hover,
    .feedback-btn:hover span {
        color: var(--fpf-dark-blue) !important;
    }

    .feedback-btn:hover {
        transform: translateY(-2px);
        background: #ffffff;
        border-color: #ffffff;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
    }

    /* Page footer (license row inside the blue band) */
    .page-footer {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 2rem;
        flex-wrap: wrap;
    }

    .page-footer img.fpf-logo {
        height: 36px;
        width: auto;
        background: #ffffff;
        padding: 0.4rem 0.6rem;
        border-radius: 8px;
        box-sizing: content-box;
    }

    .page-footer-license {
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }

    .page-footer-text {
        font-size: 0.85rem;
        color: #ffffff !important;
    }

    .workflow-section-boxes {
        display: flex;
        gap: 1rem;
        align-items: stretch;
        margin: 0.5rem 0 1rem 0;
    }

    .workflow-section-box {
        flex: 1;
        display: flex;
        flex-direction: column;
    }

    /* Download buttons need explicit transition — they render as .stDownloadButton, not .stButton,
       so the global .stButton > button transition rule does not reach them. */
    .st-key-download_csv_button button,
    .st-key-download_excel_button button {
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease !important;
    }

    /* wf_tab buttons: ensure 0.3s transition wins over Streamlit's built-in shorter default */
    [class*="st-key-wf_tab_"] button {
        transition: all 0.3s ease !important;
    }

    /* Clear and download buttons — hover: zoom + shadow, no background change */
    .st-key-new_analysis_manual_button button:hover,
    .st-key-new_analysis_upload_button button:hover,
    .st-key-clear_data_results_button button:hover,
    .st-key-download_csv_button button:hover,
    .st-key-download_excel_button button:hover {
        transform: scale(1.03);
        box-shadow: var(--fpf-shadow);
        background: var(--background-color);
    }

    /* Hide sidebar and its toggle completely */
    section[data-testid="stSidebar"] { display: none !important; }
    [data-testid="collapsedControl"] { display: none !important; }

    /* Sample data button — matches main workflow button style */
    .st-key-sample_data_button button {
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
        border-radius: 12px;
        min-height: 2.6rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        box-shadow: var(--fpf-shadow);
    }

    .st-key-sample_data_button button:hover {
        transform: scale(1.03);
        box-shadow: var(--fpf-shadow-strong);
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
    }

    .st-key-sample_data_button button:focus-visible {
        outline: 3px solid rgba(37, 90, 167, 0.35);
        outline-offset: 1px;
    }

    /* Main workflow button */
    .st-key-main_workflow_button button {
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
        border-radius: 12px;
        min-height: 2.6rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        box-shadow: var(--fpf-shadow);
    }

    .st-key-main_workflow_button button:hover {
        transform: scale(1.03);
        box-shadow: var(--fpf-shadow-strong);
        background: var(--fpf-gradient);
        color: #ffffff;
        border: none;
    }

    .st-key-main_workflow_button button:focus-visible {
        outline: 3px solid rgba(37, 90, 167, 0.35);
        outline-offset: 1px;
    }

    /* Grouping config panel */
    .st-key-grouping_config_panel {
        background: rgba(37, 90, 167, 0.06);
        border: 1px solid var(--fpf-border);
        border-radius: 12px;
        padding: 0.75rem 1.25rem 0.5rem;
        margin: 0 0 1.25rem 0;
    }

    /* Page footer */
    .page-footer {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 2rem;
        padding: 0.5rem 0 1rem 0;
        flex-wrap: wrap;
    }

    .page-footer img.fpf-logo {
        height: 36px;
        width: auto;
    }

    .page-footer-license {
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }

    .page-footer-text {
        font-size: 0.85rem;
        color: var(--fpf-muted);
    }

    @media (max-width: 768px) {
        .main-header {
            font-size: 2.2rem;
            padding: 0.5rem 0;
        }

        .workflow-section-boxes {
            flex-direction: column;
        }
    }
</style>
"""


# NOTE: This must run as a real <script> via st.components.v1.html (an iframe),
# NOT st.markdown — Streamlit strips <script> tags from markdown, so the head
# injection never executes there. From inside the iframe we target the PARENT
# document's <head> (same origin), which is the actual page browsers read for
# the manifest and apple-touch-icon.
PWA_HEAD = """
<script>
(function () {
  var doc = window.parent.document;
  function addHead(tag, attrs) {
    var sel = tag + '[' + (attrs.rel ? 'rel="' + attrs.rel + '"' : 'href="' + attrs.href + '"') + ']';
    if (doc.querySelector(sel)) return;
    var el = doc.createElement(tag);
    Object.keys(attrs).forEach(function(k) { el.setAttribute(k, attrs[k]); });
    doc.head.appendChild(el);
  }
  function addMeta(name, content) {
    if (doc.querySelector('meta[name="' + name + '"]')) return;
    var el = doc.createElement('meta');
    el.name = name; el.content = content;
    doc.head.appendChild(el);
  }
  addHead('link', { rel: 'manifest',         href: '/app/static/manifest.json' });
  addHead('link', { rel: 'apple-touch-icon', href: '/app/static/apple-touch-icon.png' });
  addMeta('mobile-web-app-capable',            'yes');
  addMeta('apple-mobile-web-app-capable',      'yes');
  addMeta('apple-mobile-web-app-status-bar-style', 'default');
  addMeta('apple-mobile-web-app-title',        'FCCgroup');
  addMeta('theme-color',                       '#255aa7');
})();
</script>
"""


def apply_global_styles() -> None:
    """Apply shared CSS styles and PWA meta tags for the app."""
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
    # Inject PWA head tags via a zero-height iframe component so the <script>
    # actually executes (st.markdown would strip it).
    components.html(PWA_HEAD, height=0, width=0)


def render_page_header(active_page: str = "main") -> tuple[bool, bool, bool]:
    """Render app title and nav tabs. Returns (go_to_workflow, go_to_analysis, go_to_priority)."""
    image_path = Path(__file__).resolve().parents[1] / "static" / "FCCgroup_logo_signet.svg"
    image_src = _svg_as_data_uri(image_path)

    st.markdown(
        f'<h1 class="main-header"><img src="{image_src}" alt="FCCgroup logo"><span class="highlight">FCCgroup</span></h1>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p class="subtitle">Identify and classify Food Contact Chemicals (FCCs) using FPF\'s integrated databases and structural analysis</p>',
        unsafe_allow_html=True,
    )

    nav_pages = [
        ("main", "nav_analysis_button", "🔬 Analysis"),
        ("priority", "nav_priority_button", "🍜 FCC groups"),
        ("workflow", "nav_workflow_button", "📖 How to use"),
    ]

    nav_css = ""
    for page, key, _ in nav_pages:
        is_active = active_page == page
        bg = "#255aa7" if is_active else "transparent"
        color = "#ffffff" if is_active else "inherit"
        border = "none" if is_active else "1px solid rgba(128,128,128,0.4)"
        nav_css += f"""
        .st-key-{key} button {{
            background: {bg}; color: {color}; border: {border};
            border-radius: 12px; font-weight: 700; min-height: 2.4rem;
        }}
        .st-key-{key} button:hover {{
            background: {bg}; color: {color}; border: {border};
            transform: scale(1.03); box-shadow: var(--fpf-shadow);
        }}
        """

    st.markdown(f"<style>{nav_css}</style>", unsafe_allow_html=True)

    _, center_col, _ = st.columns([1, 3, 1])
    with center_col:
        clicks = [
            nav_col.button(label, key=key, use_container_width=True)
            for nav_col, (_, key, label) in zip(st.columns(len(nav_pages)), nav_pages)
        ]

    go_to_analysis, go_to_priority, go_to_workflow = clicks
    return go_to_workflow, go_to_analysis, go_to_priority


_ISSUES_BASE_URL = "https://github.com/Food-Packaging-Forum/FCCgroup-app/issues/new"
_FEEDBACK_OPTIONS = [
    ("🐛", "Report a bug", f"{_ISSUES_BASE_URL}?template=bug_report.md"),
    ("💡", "Request a feature", f"{_ISSUES_BASE_URL}?template=feature_request.md"),
    ("💬", "Other feedback", _ISSUES_BASE_URL),
]


def _feedback_html() -> str:
    """Build the feedback buttons block linking to GitHub issue templates."""
    buttons_html = "".join(
        f'<a href="{url}" target="_blank" rel="noopener noreferrer" class="feedback-btn">'
        f'<span>{icon}</span><span>{label}</span></a>'
        for icon, label, url in _FEEDBACK_OPTIONS
    )
    return (
        '<div class="feedback-widget">'
        '<div class="feedback-widget-title">Have feedback? Help us improve FCCgroup</div>'
        f'<div class="feedback-btn-row">{buttons_html}</div>'
        '</div>'
    )


def render_footer() -> None:
    """Render full-width blue footer band with feedback buttons, logo, and license."""
    fpf_logo_path = Path(__file__).resolve().parents[1] / "assets" / "fpf_logo_RGB_vector_SVG.svg"
    fpf_logo_src = _svg_as_data_uri(fpf_logo_path)

    st.markdown(
        f"""
        <div class="footer-band">
            <div class="footer-band-inner">
                {_feedback_html()}
                <div class="page-footer">
                    <img src="{fpf_logo_src}" class="fpf-logo" alt="Food Packaging Forum">
                    <div class="page-footer-license">
                        <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" style="line-height:0;">
                            <img src="https://licensebuttons.net/l/by-sa/4.0/88x31.png" alt="CC BY-SA 4.0">
                        </a>
                        <span class="page-footer-text">© 2026 Food Packaging Forum — CC BY-SA 4.0</span>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def apply_mode_button_styles(is_manual_mode: bool) -> None:
    """Style the mode selector buttons according to selected mode."""
    is_upload_mode = not is_manual_mode

    manual_background = "#255aa7" if is_manual_mode else "transparent"
    manual_color = "#ffffff" if is_manual_mode else "inherit"
    manual_border = "none" if is_manual_mode else "1px solid rgba(128, 128, 128, 0.4)"
    manual_shadow = "0 6px 16px rgba(37, 90, 167, 0.28)" if is_manual_mode else "0 2px 8px rgba(0, 0, 0, 0.08)"

    upload_background = "#255aa7" if is_upload_mode else "transparent"
    upload_color = "#ffffff" if is_upload_mode else "inherit"
    upload_border = "none" if is_upload_mode else "1px solid rgba(128, 128, 128, 0.4)"
    upload_shadow = "0 6px 16px rgba(37, 90, 167, 0.28)" if is_upload_mode else "0 2px 8px rgba(0, 0, 0, 0.08)"

    st.markdown(
        f"""
        <style>
        .st-key-mode_manual_button button,
        .st-key-mode_upload_button button {{
            min-height: 110px;
            border-radius: 16px;
            padding: 1rem 1.25rem;
            display: grid;
            grid-template-columns: 2.6rem 1fr;
            gap: 0.35rem;
            align-items: center;
        }}

        .st-key-mode_manual_button button p,
        .st-key-mode_upload_button button p {{
            white-space: pre-line;
            line-height: 1.35;
            font-size: 1rem;
            font-weight: 600;
            text-align: left;
        }}

        @media (max-width: 640px) {{
            .st-key-mode_manual_button button,
            .st-key-mode_upload_button button {{
                grid-template-columns: 1fr;
                gap: 0.25rem;
                justify-items: center;
                text-align: center;
                padding: 0.9rem 1rem;
            }}

            .st-key-mode_manual_button button p,
            .st-key-mode_upload_button button p {{
                text-align: center;
            }}
        }}

        .st-key-mode_manual_button button::before {{
            content: "✏️";
            font-size: 2rem;
            line-height: 1;
            text-align: center;
        }}

        .st-key-mode_upload_button button::before {{
            content: "📤";
            font-size: 2rem;
            line-height: 1;
            text-align: center;
        }}

        .st-key-mode_manual_button button {{
            background: {manual_background};
            color: {manual_color};
            border: {manual_border};
            box-shadow: {manual_shadow};
        }}

        .st-key-mode_manual_button button:hover {{
            background: {manual_background};
            color: {manual_color};
            border: {manual_border};
            box-shadow: var(--fpf-shadow-strong);
            transform: scale(1.03);
        }}

        .st-key-mode_upload_button button {{
            background: {upload_background};
            color: {upload_color};
            border: {upload_border};
            box-shadow: {upload_shadow};
        }}

        .st-key-mode_upload_button button:hover {{
            background: {upload_background};
            color: {upload_color};
            border: {upload_border};
            box-shadow: var(--fpf-shadow-strong);
            transform: scale(1.03);
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def apply_group_button_styles() -> None:
    """Style the group selector buttons like the input mode buttons (blue when active)."""
    st.markdown(
        """
        <style>
        /* The icons line sits over the bottom of its button, centered. */
        [class*="st-key-group_card_"] {
            gap: 0;
            /* Icon size; the button's bottom padding is derived from it, so the icons
               always fit under a three-line name instead of running into it. */
            --icons-size: 1.25rem;
        }

        /* Zero-height row shifted up over the button's bottom padding (icons end 0.3rem
           above the button's bottom edge); transform, unlike a negative margin, leaves
           the card's height untouched. */
        [class*="st-key-group_card_"] [data-testid="stElementContainer"]:has(.group-icons) {
            height: 0;
            transform: translateY(calc(-0.3rem - var(--icons-size)));
            overflow: visible;
            pointer-events: none;
            position: relative;
            z-index: 1;
        }

        .group-icons {
            text-align: center;
            line-height: 1;
            letter-spacing: 0.15rem;
        }

        .group-icons span {
            font-size: var(--icons-size) !important;
        }

        /* One fixed height for every group button: room for three label lines
           (0.6rem + 3 x 1.35rem) plus the icons row, so long names that wrap do not
           change the size or reach the icons. */
        [class*="st-key-priority_group_button_"] button {
            height: 6.4rem;
            min-height: 6.4rem;
            border-radius: 16px;
            padding: 0.6rem 1rem calc(var(--icons-size) + 0.5rem) 1rem;
            background: transparent;
            color: inherit;
            border: 1px solid rgba(128, 128, 128, 0.4);
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        }

        [class*="st-key-priority_group_button_"] button p {
            display: -webkit-box;
            -webkit-line-clamp: 3;
            -webkit-box-orient: vertical;
            overflow: hidden;
            line-height: 1.35;
            font-size: 1rem;
            font-weight: 600;
            text-align: center;
        }

        [class*="st-key-priority_group_button_"] button[data-testid="stBaseButton-primary"] {
            background: #255aa7;
            color: #ffffff;
            border: none;
            box-shadow: 0 6px 16px rgba(37, 90, 167, 0.28);
        }

        [class*="st-key-priority_group_button_"] button:hover {
            box-shadow: var(--fpf-shadow-strong);
            transform: scale(1.03);
        }

        [class*="st-key-priority_group_button_"] button[data-testid="stBaseButton-secondary"]:hover {
            background: transparent;
            color: inherit;
            border: 1px solid rgba(128, 128, 128, 0.4);
        }

        [class*="st-key-priority_group_button_"] button[data-testid="stBaseButton-primary"]:hover {
            background: #255aa7;
            color: #ffffff;
        }

        /* Jumping between the groups and the data. */
        [data-testid="stMain"], [data-testid="stAppViewContainer"] {
            scroll-behavior: smooth;
        }

        /* Clear Streamlit's fixed top bar when a link lands on these. */
        #fcc-groups, #summary-dashboard {
            scroll-margin-top: 4.5rem;
        }

        /* "Go to the data" and "Back to the groups": one pill style for both. */
        .group-jump-link {
            display: inline-block;
            margin: 0.25rem 0 0.5rem 0;
            padding: 0.55rem 1.3rem;
            border-radius: 999px;
            background: #255aa7;
            color: #ffffff !important;
            font-weight: 600;
            text-decoration: none !important;
            box-shadow: 0 6px 16px rgba(37, 90, 167, 0.28);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .group-jump-link:hover {
            transform: translateY(1px);
            box-shadow: var(--fpf-shadow-strong);
        }

        .back-to-groups {
            text-align: right;
        }

        /* Wide screens: each section's blocks scroll inside a box of capped height (about
           two and a half rows), so both sections and the data are close together.
           The global styles force overflow: visible on every stVerticalBlock, so this
           selector names the element type too, to outrank that rule. The fade hints at
           more below; the bottom padding is as tall as the fade, so at the end of the
           list the last blocks are fully visible. */
        div[data-testid="stVerticalBlock"][class*="st-key-group_scroll_"] {
            max-height: min(18rem, 45vh);
            overflow-y: auto !important;
            overflow-x: hidden !important;
            overscroll-behavior: contain;
            padding: 0.3rem 0.6rem 2rem 0.4rem;
            -webkit-mask-image: linear-gradient(to bottom, #000 calc(100% - 2rem), transparent);
            mask-image: linear-gradient(to bottom, #000 calc(100% - 2rem), transparent);
            scrollbar-width: thin;
        }

        .group-scroll-hint {
            margin: 0;
            text-align: center;
            font-size: 0.8rem;
            opacity: 0.7;
        }

        /* Reason chips: the letter icon in the same color as on the blocks. */
        .st-key-priority_group_reasons button p::first-letter {
            font-size: 1.3em;
        }

        .st-key-priority_group_reasons button:nth-child(1) p::first-letter { color: #DB2752; }
        .st-key-priority_group_reasons button:nth-child(2) p::first-letter { color: #F4AD20; }
        .st-key-priority_group_reasons button:nth-child(3) p::first-letter { color: #91125F; }

        /* Group blocks: one flex row per section, wrapped into four per line. */
        [class*="st-key-group_grid_"] {
            flex-wrap: wrap !important;
            gap: 1rem !important;
        }

        [class*="st-key-group_grid_"] > * {
            flex: 0 0 calc((100% - 3rem) / 4) !important;
            width: auto !important;
            min-width: 0 !important;
            max-width: none !important;
        }

        .group-swipe-hint {
            display: none;
        }

        /* Small laptops and tablets: three per line, shorter blocks. */
        @media (max-width: 1024px) {
            [class*="st-key-group_grid_"] > * {
                flex-basis: calc((100% - 2rem) / 3) !important;
            }

            /* 0.6rem + 3 lines x 0.9rem x 1.35 + icons padding */
            [class*="st-key-priority_group_button_"] button {
                height: 6rem;
                min-height: 6rem;
            }

            [class*="st-key-priority_group_button_"] button p {
                font-size: 0.9rem;
            }
        }

        /* Phones: each section is a single strip swiped sideways, two compact blocks in view. */
        @media (max-width: 640px) {
            /* The strips are short already: no inner vertical scrolling on phones. */
            div[data-testid="stVerticalBlock"][class*="st-key-group_scroll_"] {
                max-height: none;
                overflow: visible !important;
                padding: 0;
                -webkit-mask-image: none;
                mask-image: none;
            }

            .group-scroll-hint {
                display: none;
            }

            [class*="st-key-group_grid_"] {
                flex-wrap: nowrap !important;
                overflow-x: auto !important;
                overflow-y: hidden !important;
                scroll-snap-type: x mandatory;
                -webkit-overflow-scrolling: touch;
                gap: 0.75rem !important;
                padding: 0.3rem 0.2rem 0.8rem 0.2rem;
            }

            [class*="st-key-group_grid_"] > * {
                flex: 0 0 44% !important;
                scroll-snap-align: start;
            }

            [class*="st-key-group_card_"] {
                --icons-size: 1.1rem;
            }

            /* 0.4rem + 3 lines x 0.85rem x 1.25 + icons padding */
            [class*="st-key-priority_group_button_"] button {
                height: 5.5rem;
                min-height: 5.5rem;
                padding: 0.4rem 0.6rem calc(var(--icons-size) + 0.7rem) 0.6rem;
            }

            [class*="st-key-priority_group_button_"] button p {
                font-size: 0.85rem;
                line-height: 1.25;
            }

            /* Scaling on hover would be clipped by the strip. */
            [class*="st-key-priority_group_button_"] button:hover {
                transform: none;
            }

            .group-jump-link {
                display: block;
                text-align: center;
                font-size: 0.95rem;
            }

            .group-swipe-hint {
                display: block;
                margin: 0;
                font-size: 0.8rem;
                opacity: 0.7;
            }
        }

        .group-buttons-title {
            font-size: 1.25rem;
            font-weight: 700;
            font-family: 'Poppins', 'Segoe UI', sans-serif;
            color: var(--fpf-blue);
            margin: 1.5rem 0 0.5rem 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
