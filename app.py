from pathlib import Path
from PIL import Image, ImageDraw
import streamlit as st
from data.content import CONTENT, PROJECTS, TOOLS, CONTACT_LINKS, MANUAL_PHOTOS, ABOUT_PHOTO

BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title="Lucía Vidal Colmenero — Product Design",
    page_icon="◻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "lang" not in st.session_state:
    st.session_state.lang = "ES"
if "selected_project" not in st.session_state:
    st.session_state.selected_project = None


def load_image_safe(rel_path: str, label: str = "IMAGE", size=(900, 620)):
    full_path = BASE_DIR / rel_path
    if full_path.exists():
        return Image.open(full_path)
    img = Image.new("RGB", size, color=(216, 216, 211))
    draw = ImageDraw.Draw(img)
    draw.rectangle([20, 20, size[0] - 20, size[1] - 20], outline=(150, 150, 145), width=2)
    draw.text((40, size[1] // 2 - 10), f"{label} ({rel_path})", fill=(90, 90, 86))
    return img


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;700;800&family=Space+Mono:wght@400;700&display=swap');

    header[data-testid="stHeader"], footer, #MainMenu {visibility: hidden;}
    .stApp {
        background-color: #ECECE9;
        color: #161616;
        font-family: 'Inter', sans-serif;
    }
    .block-container {
        max-width: 1380px;
        padding-top: 1.5rem;
        padding-bottom: 4rem;
        padding-left: 3rem;
        padding-right: 3rem;
    }
    .mono-label {
        font-family: 'Space Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.08em;
        color: #666662;
        text-transform: uppercase;
    }
    .thin-rule {
        border: none;
        border-top: 1px solid #C8C8C3;
        margin: 1.2rem 0 2rem 0;
    }
    .hero-title {
        font-size: clamp(3.4rem, 8.2vw, 7.2rem);
        font-weight: 800;
        line-height: 0.92;
        letter-spacing: -0.04em;
        margin: 1.5rem 0 1.8rem 0;
        color: #141414;
    }
    .hero-outline {
        color: transparent;
        -webkit-text-stroke: 1.6px #141414;
    }
    .hero-sub {
        max-width: 390px;
        font-size: 0.88rem;
        line-height: 1.55;
        color: #3A3A38;
        margin-bottom: 3rem;
    }
    .section-big-title {
        font-size: clamp(2.8rem, 6vw, 5.4rem);
        font-weight: 700;
        letter-spacing: -0.035em;
        line-height: 0.98;
        margin: 0.4rem 0 1.2rem 0;
        color: #141414;
    }
    .project-title {
        font-size: 1.75rem;
        font-weight: 500;
        letter-spacing: -0.02em;
        margin: 0.55rem 0 0.15rem 0;
        color: #141414;
    }
    .project-detail-box {
        background-color: #E3E3DF;
        border: 1px solid #BDBDB7;
        padding: 1.8rem 2rem;
        margin: 1.5rem 0 2.5rem 0;
    }
    .contact-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-top: 1px solid #C8C8C3;
        padding: 1.35rem 0.4rem;
        text-decoration: none !important;
        color: #141414 !important;
        transition: background-color 0.2s ease;
    }
    .contact-row:hover {
        background-color: #E2E2DD;
    }
    .contact-row-last {
        border-bottom: 1px solid #C8C8C3;
    }
    .contact-platform {
        font-size: 1.7rem;
        font-weight: 400;
        letter-spacing: -0.02em;
    }
    .contact-handle {
        font-size: 0.9rem;
        color: #4A4A47;
    }
    div.stButton > button {
        background-color: transparent;
        color: #161616;
        border: 1px solid #B5B5AF;
        border-radius: 0px;
        font-family: 'Space Mono', monospace;
        font-size: 0.72rem;
        padding: 0.35rem 0.75rem;
        transition: all 0.15s ease;
    }
    div.stButton > button:hover {
        background-color: #161616;
        color: #ECECE9;
        border-color: #161616;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

t = CONTENT[st.session_state.lang]

top_left, top_nav, top_lang = st.columns([3.2, 4.5, 1.8])
with top_left:
    st.markdown('<div class="mono-label">LVC / 2024–26</div>', unsafe_allow_html=True)

with top_nav:
    st.markdown(
        f"""
        <div class="mono-label" style="text-align:right;">
            <a href="#projects" style="color:#444;text-decoration:none;margin-right:16px;">{t['nav_projects']}</a>
            <a href="#manual" style="color:#444;text-decoration:none;margin-right:16px;">{t['nav_manual']} ↗</a>
            <a href="#about" style="color:#444;text-decoration:none;margin-right:16px;">{t['nav_about']} ↗</a>
            <a href="#contact" style="color:#444;text-decoration:none;">{t['nav_contact']} ↗</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

with top_lang:
    c1, c2, c3 = st.columns(3)
    for col, code in zip([c1, c2, c3], ["CA", "ES", "EN"]):
        with col:
            label = f"[{code}]" if st.session_state.lang == code else code
            if st.button(label, key=f"lang_{code}", use_container_width=True):
                st.session_state.lang = code
                st.rerun()

st.markdown('<hr class="thin-rule">', unsafe_allow_html=True)

st.markdown(
    """
    <div id="top"></div>
    <h1 class="hero-title">
        LUCÍA<br>
        <span class="hero-outline">VIDAL</span><br>
        COLMENERO.
    </h1>
    """,
    unsafe_allow_html=True,
)
st.markdown(f'<p class="hero-sub">{t["hero_subtitle"]}</p>', unsafe_allow_html=True)
st.markdown('<hr class="thin-rule">', unsafe_allow_html=True)

st.markdown(f'<div id="projects" class="mono-label">{t["index_label"]}</div>', unsafe_allow_html=True)
st.write("")


def render_project_card(proj):
    lang = st.session_state.lang
    st.markdown(f'<div class="mono-label">{proj["num"]} / {proj["year"]}</div>', unsafe_allow_html=True)
    img = load_image_safe(proj["cover"], label=proj["title"])
    st.image(img, use_container_width=True)
    st.markdown(f'<div class="project-title">{proj["title"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="mono-label" style="margin-bottom:0.6rem;">{proj["category"][lang]}</div>', unsafe_allow_html=True)

    is_open = st.session_state.selected_project == proj["id"]
    btn_label = t["close_project"] if is_open else t["open_project"]
    if st.button(btn_label, key=f"btn_{proj['id']}"):
        st.session_state.selected_project = None if is_open else proj["id"]
        st.rerun()


def render_project_detail(proj):
    lang = st.session_state.lang
    st.markdown('<div class="project-detail-box">', unsafe_allow_html=True)
    head_l, head_r = st.columns([5, 1])
    with head_l:
        st.markdown(f'<div class="mono-label">{proj["num"]} / {proj["year"]} — {proj["category"][lang]}</div>', unsafe_allow_html=True)
        st.markdown(f"### {proj['title']}")
    with head_r:
        if st.button(t["close_project"], key=f"close_top_{proj['id']}", use_container_width=True):
            st.session_state.selected_project = None
            st.rerun()

    st.write(proj["description"][lang])
    st.markdown(f'<div class="mono-label" style="margin:1rem 0 0.6rem 0;">{t["gallery_label"]}</div>', unsafe_allow_html=True)

    gal_cols = st.columns(len(proj["gallery"]))
    for idx, g_path in enumerate(proj["gallery"]):
        with gal_cols[idx]:
            st.image(load_image_safe(g_path, label=f"{proj['title']} #{idx+1}"), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


pairs = [(PROJECTS[0], PROJECTS[1]), (PROJECTS[2], PROJECTS[3]), (PROJECTS[4], PROJECTS[5])]
for left_p, right_p in pairs:
    col_l, col_gap, col_r = st.columns([1.05, 0.15, 0.95])
    with col_l:
        render_project_card(left_p)
    with col_r:
        st.markdown("<div style='height: 4.5rem;'></div>", unsafe_allow_html=True)
        render_project_card(right_p)

    for p in (left_p, right_p):
        if st.session_state.selected_project == p["id"]:
            render_project_detail(p)

    st.write("")

col_l7, col_gap7, col_r7 = st.columns([1.05, 0.15, 0.95])
with col_l7:
    render_project_card(PROJECTS[6])
if st.session_state.selected_project == PROJECTS[6]["id"]:
    render_project_detail(PROJECTS[6])

st.markdown('<hr class="thin-rule">', unsafe_allow_html=True)

st.markdown(f'<div id="manual" class="mono-label">{t["manual_label"]}</div>', unsafe_allow_html=True)
st.markdown(f'<h2 class="section-big-title">{t["manual_title"]}</h2>', unsafe_allow_html=True)
st.markdown(f'<p style="max-width:560px;font-size:0.95rem;line-height:1.65;color:#2E2E2C;margin-bottom:2rem;">{t["manual_text"]}</p>', unsafe_allow_html=True)

m_cols = st.columns(len(MANUAL_PHOTOS))
for idx, m_path in enumerate(MANUAL_PHOTOS):
    with m_cols[idx]:
        st.image(load_image_safe(m_path, label=f"TALLER 0{idx+1}", size=(700, 750)), use_container_width=True)

st.markdown('<hr class="thin-rule">', unsafe_allow_html=True)

st.markdown(f'<div id="about" class="mono-label">{t["about_label"]}</div>', unsafe_allow_html=True)
st.write("")
ab_img_col, ab_gap, ab_txt_col = st.columns([0.9, 0.15, 1.1])
with ab_img_col:
    st.image(load_image_safe(ABOUT_PHOTO, label="LUCÍA VIDAL", size=(750, 920)), use_container_width=True)

with ab_txt_col:
    st.markdown('<h2 class="section-big-title" style="font-size:clamp(2.4rem,4.5vw,4rem);">Lucía Vidal<br>Colmenero.</h2>', unsafe_allow_html=True)
    for para in t["about_paragraphs"]:
        st.markdown(f'<p style="font-size:0.93rem;line-height:1.68;color:#2B2B29;">{para}</p>', unsafe_allow_html=True)

    st.markdown(f'<div style="font-weight:700;margin-top:1.5rem;margin-bottom:0.5rem;">{t["tools_title"]}</div>', unsafe_allow_html=True)
    tools_html = "".join([f"<div style='font-size:0.9rem;color:#2B2B29;margin-bottom:0.2rem;'>• {tool}</div>" for tool in TOOLS])
    st.markdown(tools_html, unsafe_allow_html=True)

st.markdown('<hr class="thin-rule">', unsafe_allow_html=True)

st.markdown(f'<div id="contact" class="mono-label">{t["contact_label"]}</div>', unsafe_allow_html=True)
st.markdown(f'<h2 class="section-big-title">{t["contact_title"]}</h2>', unsafe_allow_html=True)
st.markdown(f'<p class="hero-sub">{t["contact_subtitle"]}</p>', unsafe_allow_html=True)

for idx, item in enumerate(CONTACT_LINKS):
    last_cls = "contact-row-last" if idx == len(CONTACT_LINKS) - 1 else ""
    st.markdown(
        f"""
        <a class="contact-row {last_cls}" href="{item['url']}" target="_blank">
            <div>
                <span class="mono-label" style="margin-right:1.4rem;">{item['num']}</span>
                <span class="contact-platform">{item['platform']}</span>
            </div>
            <div class="contact-handle">{item['label']} &nbsp;&nbsp;&nbsp; ↗</div>
        </a>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    f"""
    <div style="display:flex;justify-content:space-between;margin-top:2.5rem;" class="mono-label">
        <span>© LUCÍA VIDAL COLMENERO</span>
        <a href="#top" style="color:#444;text-decoration:none;">{t['back_to_top']}</a>
    </div>
    """,
    unsafe_allow_html=True,
)
