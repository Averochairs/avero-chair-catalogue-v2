from __future__ import annotations

import json
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
DATA_FILE = APP_DIR / "chairs.json"

st.set_page_config(page_title="Avero — Café Chairs, Collection 2026", page_icon="🪑", layout="wide", initial_sidebar_state="collapsed")

@st.cache_data
def load_chairs():
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

CHAIRS = load_chairs()
CHAIR_BY_KEY = {c["key"]: c for c in CHAIRS}
ALL_COLOURS = sorted({colour[0] for chair in CHAIRS for colour in chair.get("cols", [])})

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&display=swap');
:root { --av-orange:#e8532b; --av-cream:#fff3e6; --av-ink:#211712; --av-muted:#806f62; }
.stApp { background:#f8f3ec; color:var(--av-ink); font-family:'DM Sans',sans-serif; }
[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1440px; padding-top:1.1rem; padding-bottom:4rem; }
.av-nav { display:flex; justify-content:space-between; align-items:center; padding:8px 0 22px; color:#3a241b; border-bottom:1px solid #dfd2c5; margin-bottom:28px; }
.av-logo { font-family:Archivo,sans-serif; font-size:1.45rem; font-weight:900; letter-spacing:-.07em; }
.av-logo span { color:var(--av-orange); }
.av-kicker { font-family:'DM Mono',monospace; font-size:.72rem; letter-spacing:.14em; text-transform:uppercase; color:#785c4a; }
.av-hero { border-radius:24px; padding:clamp(28px,5vw,68px); background:radial-gradient(110% 120% at 5% 0%,#ff9b52 0%,#e8532b 45%,#7d260f 100%); color:var(--av-cream); margin-bottom:18px; overflow:hidden; }
.av-hero h1 { font-family:Archivo,sans-serif; font-size:clamp(3.4rem,10vw,8.4rem); line-height:.82; letter-spacing:-.085em; font-weight:900; margin:18px 0 24px; }
.av-hero p { max-width:590px; font-size:1.04rem; line-height:1.6; color:#ffead8; }
.av-stats { display:flex; flex-wrap:wrap; gap:32px; margin-top:34px; padding-top:20px; border-top:1px solid #ffffff55; }
.av-stat strong { display:block; font-family:Archivo,sans-serif; font-size:1.9rem; }
.av-stat span { font-family:'DM Mono',monospace; text-transform:uppercase; letter-spacing:.1em; font-size:.66rem; opacity:.82; }
.av-section { margin:35px 0 18px; }
.av-section h2 { font-family:Archivo,sans-serif; font-weight:800; font-size:clamp(1.8rem,4vw,3rem); letter-spacing:-.055em; margin:0; }
.av-muted { color:var(--av-muted); font-size:.9rem; }
.av-card { background:#fffaf4; border:1px solid #e6d9cb; border-radius:16px; padding:12px 12px 15px; margin-bottom:14px; }
.av-card h3 { font-family:Archivo,sans-serif; font-size:1.25rem; letter-spacing:-.04em; margin:8px 0 3px; }
.av-card .meta { font-family:'DM Mono',monospace; font-size:.68rem; color:#806f62; text-transform:uppercase; letter-spacing:.07em; }
.av-swatches { display:flex; gap:5px; flex-wrap:wrap; margin:9px 0 6px; }
.av-swatch { display:inline-block; width:14px; height:14px; border-radius:50%; border:1px solid #0002; }
.av-detail { background:#fffaf4; border:1px solid #e2d2c4; border-radius:22px; padding:clamp(16px,3vw,30px); margin:28px 0; }
.av-detail h2 { font-family:Archivo,sans-serif; font-size:clamp(2rem,4vw,3.6rem); line-height:1; letter-spacing:-.06em; margin:.2em 0 .4em; }
.av-tag { color:#6d594c; line-height:1.65; }
.av-no { font-family:'DM Mono',monospace; color:var(--av-orange); font-size:.75rem; letter-spacing:.12em; text-transform:uppercase; }
.av-rule { border-top:1px solid #e6d9cb; margin:18px 0; }
[data-testid="stButton"] button { border-radius:999px; font-weight:600; }
[data-testid="stButton"] button[kind="primary"] { background:#e8532b; border-color:#e8532b; color:white; }
[data-testid="stImage"] img { border-radius:11px; }
footer { visibility:hidden; }
@media (max-width:640px) { .av-stats { gap:18px; } .block-container { padding-left:1rem; padding-right:1rem; } }
</style>
""", unsafe_allow_html=True)

st.markdown("""<div class="av-nav"><div class="av-logo">avero<span>✳</span></div><div class="av-kicker">Café chairs · Collection 2026</div></div>
<div class="av-hero"><div class="av-kicker" style="color:#ffe2cc">Seats for the spaces we love</div><h1>Good chairs.<br>Good days.</h1><p>A considered collection of café, restaurant and home chairs. Find the right shape, finish and feeling for your space.</p><div class="av-stats"><div class="av-stat"><strong>24</strong><span>Designs</span></div><div class="av-stat"><strong>10+</strong><span>Colour families</span></div><div class="av-stat"><strong>2026</strong><span>Collection</span></div></div></div>""", unsafe_allow_html=True)

st.markdown('<div class="av-section"><div class="av-kicker">Find your seat</div><h2>The chair catalogue</h2><div class="av-muted">Explore the collection, narrow it down, and open a design for its details.</div></div>', unsafe_allow_html=True)

# Search and filters
f1, f2, f3, f4 = st.columns([2.2, 1.2, 1.2, 1.4])
with f1:
    query = st.text_input("Search designs", placeholder="Search chair name or description…", label_visibility="collapsed")
with f2:
    arms_only = st.checkbox("With arms")
with f3:
    cushion_only = st.checkbox("Cushion option")
with f4:
    many_colours = st.checkbox("8+ colours")
col1, col2 = st.columns([1.5, 2.5])
with col1:
    selected_colour = st.selectbox("Colour", ["All colours"] + ALL_COLOURS, index=0)
with col2:
    sort_by = st.selectbox("Sort designs", ["Original collection order", "Name (A–Z)", "Most colour options"], index=0)

filtered = []
for chair in CHAIRS:
    haystack = " ".join([chair.get("name", ""), chair.get("tag", ""), " ".join(str(v) for row in chair.get("rows", []) for v in row)])
    if query.strip() and query.strip().casefold() not in haystack.casefold():
        continue
    if arms_only and not chair.get("arms"):
        continue
    if cushion_only and not chair.get("cush"):
        continue
    if many_colours and len(chair.get("cols", [])) < 8:
        continue
    if selected_colour != "All colours" and not any(c[0] == selected_colour for c in chair.get("cols", [])):
        continue
    filtered.append(chair)
if sort_by == "Name (A–Z)":
    filtered.sort(key=lambda c: c["name"].casefold())
elif sort_by == "Most colour options":
    filtered.sort(key=lambda c: len(c.get("cols", [])), reverse=True)

st.markdown(f'<div class="av-kicker" style="margin:18px 0 12px">Showing {len(filtered)} of {len(CHAIRS)} designs</div>', unsafe_allow_html=True)

# Product cards. The selected design is held in session state.
if "selected_chair" not in st.session_state:
    st.session_state.selected_chair = None
if "selected_image" not in st.session_state:
    st.session_state.selected_image = 0

if not filtered:
    st.info("No designs match these filters. Try changing or clearing a filter.")
else:
    for start in range(0, len(filtered), 3):
        cols = st.columns(3, gap="medium")
        for slot, chair in enumerate(filtered[start:start+3]):
            with cols[slot]:
                st.markdown('<div class="av-card">', unsafe_allow_html=True)
                first_img = chair.get("imgs", [{}])[0].get("path", "") if chair.get("imgs") else ""
                if first_img and (APP_DIR / first_img).exists():
                    st.image(str(APP_DIR / first_img), use_container_width=True)
                else:
                    st.markdown("*Image unavailable*")
                st.markdown(f'<h3>{chair["name"]}</h3><div class="meta">{len(chair.get("cols", []))} colours · Design {chair["n"]:02d}</div>', unsafe_allow_html=True)
                swatches = ''.join(f'<span class="av-swatch" title="{name}" style="background:{hex_colour}"></span>' for name, hex_colour in chair.get("cols", [])[:8])
                st.markdown(f'<div class="av-swatches">{swatches}</div></div>', unsafe_allow_html=True)
                if st.button("View details →", key=f'view_{chair["key"]}', use_container_width=True, type="primary" if st.session_state.selected_chair == chair["key"] else "secondary"):
                    st.session_state.selected_chair = chair["key"]
                    st.session_state.selected_image = 0
                    st.rerun()

selected = CHAIR_BY_KEY.get(st.session_state.selected_chair) if st.session_state.selected_chair else None
if selected:
    st.markdown('<div class="av-section"><div class="av-kicker">Design details</div><h2>Your selected chair</h2></div>', unsafe_allow_html=True)
    st.markdown('<div class="av-detail">', unsafe_allow_html=True)
    left, right = st.columns([1.05, 1])
    with left:
        images = selected.get("imgs", [])
        if images:
            labels = [f'{i+1}. {im.get("caption") or "View"}' for i, im in enumerate(images)]
            current_idx = min(st.session_state.selected_image, len(images)-1)
            image_choice = st.selectbox("Gallery image", options=list(range(len(images))), format_func=lambda i: labels[i], index=current_idx, key=f'gallery_{selected["key"]}')
            st.session_state.selected_image = image_choice
            img_path = APP_DIR / images[image_choice].get("path", "")
            if img_path.exists():
                st.image(str(img_path), use_container_width=True)
            if images[image_choice].get("caption"):
                st.caption(images[image_choice]["caption"])
            if len(images) > 1:
                thumb_cols = st.columns(min(4, len(images)))
                for j, im in enumerate(images[:4]):
                    with thumb_cols[j]:
                        p = APP_DIR / im.get("path", "")
                        if p.exists():
                            st.image(str(p), use_container_width=True)
        else:
            st.info("No product images available.")
    with right:
        st.markdown(f'<div class="av-no">No. {selected["n"]:02d}</div><h2>{selected["name"]}</h2><p class="av-tag">{selected.get("tag", "")}</p>', unsafe_allow_html=True)
        st.markdown('<div class="av-rule"></div><div class="av-kicker">Style at a glance</div>', unsafe_allow_html=True)
        for label, value in selected.get("rows", []):
            st.markdown(f'**{label}**  \n{value}')
            st.markdown('<div class="av-rule" style="margin:8px 0"></div>', unsafe_allow_html=True)
        st.markdown('<div class="av-kicker">Dimensions</div>', unsafe_allow_html=True)
        labels = {"H": "Height", "L": "Length", "W": "Width", "SH": "Seat height"}
        any_dimensions = False
        for variant in selected.get("vars", []):
            title_bits = [variant.get("label", ""), variant.get("model", "")]
            title = " · ".join(x for x in title_bits if x)
            if title:
                st.markdown(f'**{title}**')
            dims = variant.get("dims", {})
            if dims:
                any_dimensions = True
                dcols = st.columns(len(dims))
                for j, (key, value) in enumerate(dims.items()):
                    with dcols[j]:
                        st.metric(labels.get(key, key), f"{value} mm")
        if not any_dimensions:
            st.caption("Dimensions on request")
        st.markdown(f'<div class="av-rule"></div><div class="av-kicker">Colours · {len(selected.get("cols", []))}</div>', unsafe_allow_html=True)
        swatches_html = ''.join(f'<span style="display:inline-flex;align-items:center;gap:7px;margin:7px 12px 3px 0;font-size:.84rem"><i class="av-swatch" style="background:{hex_colour};width:17px;height:17px"></i>{name}</span>' for name, hex_colour in selected.get("cols", []))
        st.markdown(f'<div>{swatches_html}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    nav1, nav2, nav3 = st.columns([1, 1, 2])
    idx = next(i for i, c in enumerate(CHAIRS) if c["key"] == selected["key"])
    with nav1:
        if st.button("← Previous", use_container_width=True):
            st.session_state.selected_chair = CHAIRS[(idx - 1) % len(CHAIRS)]["key"]
            st.session_state.selected_image = 0
            st.rerun()
    with nav2:
        if st.button("Next →", use_container_width=True):
            st.session_state.selected_chair = CHAIRS[(idx + 1) % len(CHAIRS)]["key"]
            st.session_state.selected_image = 0
            st.rerun()
    with nav3:
        if st.button("Close details", use_container_width=True):
            st.session_state.selected_chair = None
            st.session_state.selected_image = 0
            st.rerun()

st.markdown('<div class="av-rule"></div><div class="av-kicker" style="text-align:center;margin-top:25px">Avero · Café chairs, collection 2026</div>', unsafe_allow_html=True)
