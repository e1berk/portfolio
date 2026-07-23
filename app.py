import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Ege Berk Çınar | Portfolio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS (Updated for Better Readability & Bigger Name) ---
st.markdown("""
    <style>
    /* Force consistent background and text colors */
    .stApp {
        background-color: #0d1117 !important;
        color: #e6edf3 !important;
    }
    
    /* === GENEL YAZI TİPİ BOYUTU VE AİLE === */
    html, body, [class*="css"] {
        font-size: 16px !important; /* Genel gövde metni biraz büyütüldü */
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    /* === İSİM VE BAŞLIK BÜYÜTME DÜZENLEMESİ === */
    
    /* Sayfa Ana Başlığı (Ege Berk Çınar) */
    div[data-testid="stMarkdownContainer"] > h1:first-of-type {
        font-size: 52px !important; /* Çok daha büyük yapıldı */
        margin-bottom: 10px !important;
    }

    /* İsim Altı Meslek Başlığı (Founder & Independent Researcher) */
    div[data-testid="stMarkdownContainer"] > h3 > span.st-emotion-cache-1jicn95 {
        font-size: 26px !important; /* Artık daha belirgin */
        font-weight: 600 !important;
    }
    
    /* Sidebar İsim Başlığı */
    section[data-testid="stSidebar"] > div > div > div > div[data-testid="stMarkdownContainer"] > h1 {
        font-size: 32px !important; /* Sidebar'daki isim de büyütüldü */
        margin-bottom: 5px !important;
    }
    
    /* Sidebar Title Captions */
    section[data-testid="stSidebar"] > div > div > div > div[data-testid="stMarkdownContainer"] > p > span {
        font-size: 17px !important; /* Sidebar captionleri büyütüldü */
    }

    /* Main Headings (H1-H6) for other sections */
    h2, h3, h4 {
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    h2 { font-size: 36px !important; }
    h3 { font-size: 24px !important; }
    h4 { font-size: 20px !important; }
    
    /* Paragraphs and Text */
    p, li, span, div, label {
        color: #c9d1d9 !important;
        line-height: 1.8 !important; /* Okunabilirlik için satır aralığı artırıldı */
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #161b22 !important;
        border-right: 1px solid #30363d !important;
    }
    section[data-testid="stSidebar"] * {
        color: #e6edf3 !important;
    }

    /* Metric Cards Styling */
    [data-testid="stMetric"] {
        background-color: #161b22 !important;
        border: 1px solid #30363d !important;
        padding: 1rem !important;
        border-radius: 8px !important;
    }
    [data-testid="stMetricLabel"] {
        color: #8b949e !important;
        font-size: 16px !important; /* Metrik etiketleri büyütüldü */
    }
    [data-testid="stMetricValue"] {
        color: #58a6ff !important;
        font-size: 40px !important; /* Metrik değerleri büyütüldü */
        font-weight: bold !important;
    }
    [data-testid="stMetricDelta"] {
        color: #3fb950 !important;
        font-size: 17px !important; /* Metrik alt metinleri büyütüldü */
    }

    /* Expander Fixes */
    .streamlit-expanderHeader {
        background-color: #161b22 !important;
        color: #ffffff !important;
        border-radius: 6px !important;
        font-size: 18px !important; /* Expander başlığı büyütüldü */
    }
    .streamlit-expanderContent {
        background-color: #0d1117 !important;
        border: 1px solid #30363d !important;
        border-top: none !important;
        border-bottom-left-radius: 6px !important;
        border-bottom-right-radius: 6px !important;
    }
    /* İçerik içindeki listeler ve metinler */
    .streamlit-expanderContent li, .streamlit-expanderContent p {
        font-size: 17px !important;
    }

    /* Custom Badges */
    .badge-primary { background-color: #1f6beb; color: #ffffff !important; padding: 6px 16px; border-radius: 9999px; font-weight: 600; font-size: 17px !important; display: inline-block; }
    .badge-success { background-color: #238636; color: #ffffff !important; padding: 6px 16px; border-radius: 9999px; font-weight: 600; font-size: 17px !important; display: inline-block; }
    .badge-warning { background-color: #9e6a03; color: #ffffff !important; padding: 6px 16px; border-radius: 9999px; font-weight: 600; font-size: 17px !important; display: inline-block; }

    /* Info Box Fix */
    div[data-testid="stMarkdownContainer"] > div.stAlert {
        background-color: #161b22 !important;
        color: #e6edf3 !important;
        border: 1px solid #30363d !important;
        padding: 1.5rem !important;
    }
    /* Info box içindeki metinler */
    div.stAlert p {
        font-size: 17px !important;
    }

    /* Clean Dividers */
    hr { border-top: 1px solid #30363d !important; margin: 3rem 0 !important; }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.title("Ege Berk Çınar")
    st.caption("AI, Sustainability & Innovation Researcher")
    st.markdown("📍 Aydın, Turkey")
    
    st.divider()
    
    # Contact
    st.subheader("📫 Contact")
    st.markdown("✉️ cinaregeberk00@gmail.com")
    st.markdown("📞 +90 505 093 4509")
    st.markdown("[🔗 LinkedIn Profile](https://linkedin.com/in/egeberkcinar)")

    st.divider()

    # Competencies
    st.subheader("🛠️ Core Competencies")
    st.write("""
    • Business Development & Pitching  
    • R&D & System Architecture  
    • Project Management  
    • Public Speaking  
    """)

    st.subheader("💻 Tools & Tech")
    st.write("""
    • Python & Data Science  
    • AI / Machine Learning  
    • API Integration & Prompt Eng.  
    """)

    st.subheader("🌐 Languages")
    st.write("""
    🇹🇷 **Turkish:** Native  
    🇬🇧 **English:** C1 (Advanced)  
    """)

# --- HEADER SECTION ---
col_head1, col_head2 = st.columns([3, 1])
with col_head1:
    st.title("Ege Berk Çınar")
    st.markdown("### :blue[Founder & Independent Researcher]")
    st.write("""
    Researcher developing R&D projects and building impact-driven communities at the intersection of artificial intelligence, sustainability, and technology-focused social entrepreneurship. Leading nationally and internationally accepted aerospace publications, award-winning technology ventures, and youth-oriented ecosystem initiatives.
    """)

with col_head2:
    st.metric(label="High School Graduation GPA", value="98.5 / 100", delta="Ortaklar Science High School")

st.divider()

# --- HIGHLIGHTED ACHIEVEMENTS (KPI CARDS) ---
st.subheader("🏆 Highlighted Achievements")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric("🛰️ IAC 2026", "Oral Presenter", "SCOPUS / EI Indexed")
with kpi2:
    st.metric("🌾 TROIA", "COP31 Candidate", "TEKNOFEST Agriculture")
with kpi3:
    st.metric("🌱 KarbonAT", "Top 17 Nationally", "Samsung Solve 1/4 Finalist")
with kpi4:
    st.metric("🏛️ Leadership", "250+ Students", "VisionUp! & Academy")

st.divider()

# --- FEATURED RESEARCH: IAC 2026 ---
st.header("🛰️ Featured Space Research — IAC 2026")
st.markdown("""<span class="badge-primary">77th International Astronautical Congress | Antalya, Turkey</span>""", unsafe_allow_html=True)
st.write("")

iac_l, iac_r = st.columns([2.5, 1.5])

with iac_l:
    st.subheader("FireGuard-1: AI-Based Predictive Wildfire Early Warning System")
    st.caption("Sole Author & Lead Researcher | 2025 – Present")
    st.write("""
    **FireGuard-1** is an early warning system that combines multi-source satellite data with artificial intelligence models to detect and predict wildfires before they spread. The project enables real-time risk assessment and precise perimeter tracking.
    """)
    st.markdown("""
    * **Presentation Type:** 10-Minute Oral Presentation
    * **Symposium:** B4 — 33rd IAA Symposium on Small Satellite Missions
    * **Indexing:** SCOPUS & EI Compendex indexed, assigned DOI, published in IAF Digital Library and Congress Proceedings (ISSN).
    """)

with iac_r:
    st.info("""
    **Publication Details**
    - **Session:** GTS.5
    - **Date:** October 6, 2026
    - **Location:** Hall 28, Antalya
    - **Paper ID:** IAC-26,B4,9-GTS.5,11,x114716
    """)

st.divider()

# --- VENTURES & PROJECTS ---
st.header("💡 Key Ventures & R&D Projects")

# Venture 1: TROIA
with st.expander("🌾 TROIA | AI-Powered Sustainable Agriculture", expanded=True):
    t_col1, t_col2 = st.columns([2.5, 1])
    with t_col1:
        st.markdown("**Project Lead** | 2025 - Present")
        st.write("""
        An AI agent-assisted system that optimizes crop-specific fertilizer formulations using hydrogel technology and automates supplier decision-making for farmers.
        
        * **COP31 Preparation:** Ongoing developments to showcase scalable sustainable agriculture solutions at the UN Climate Change Conference (COP31).
        * **Competitions:** Actively competing in the TEKNOFEST Agricultural Technologies category.
        """)
    with t_col2:
        st.markdown("""<span class="badge-success">Active / In Development</span>""", unsafe_allow_html=True)
        st.write("")
        st.write("• AI Autonomous Agents")
        st.write("• Hydrogel Technology")
        st.write("• COP31 Climate Goals")

# Venture 2: KarbonAT
with st.expander("🌱 KarbonAT | Sustainability Tech for Hospitality", expanded=True):
    k_col1, k_col2 = st.columns([2.5, 1])
    with k_col1:
        st.markdown("**Co-Founder** | 2024 - Present")
        st.write("""
        An AI-powered carbon footprint tracking and sustainability management platform developed for the tourism and hospitality sector.
        
        * **TEKNOFEST Achievement:** Selected as a **Top 17 National Finalist** in the Tourism Technologies category.
        * **Samsung Solve for Tomorrow:** Named a **Quarter-Finalist (Top 40 Projects)** focused on sustainable innovation and technical deployment.
        * **Field Integration:** Conducting summer pilot programs to validate system integration and real-world efficiency.
        """)
    with k_col2:
        st.markdown("""<span class="badge-warning">Pilot Testing</span>""", unsafe_allow_html=True)
        st.write("")
        st.write("• TEKNOFEST Top 17")
        st.write("• Samsung Solve Top 40")
        st.write("• LLM & Carbon Analytics")

st.divider()

# --- LEADERSHIP & COMMUNITY ---
st.header("📣 Leadership & Ecosystem Building")

lead_col1, lead_col2 = st.columns(2)

with lead_col1:
    st.subheader("🚀 Vision Up!")
    st.markdown("**Founder** | Aydın, Turkey | 2025 – Present")
    st.write("""
    A regional tech community established to promote entrepreneurship and innovation culture among youth in Aydın.
    
    * Leading regional workshops, events, and innovation webinars.
    * Building ecosystem infrastructure to empower youth in turning ideas into impactful projects.
    """)

with lead_col2:
    st.subheader("🎓 Leadership Academy")
    st.markdown("**President** | 2022 – 2024")
    st.write("""
    A student leadership organization managing a 12-person core team and reaching 250+ students across the school.
    
    * **Organized Events:** Hosted the *International Women's Day Business Summit* featuring 8 prominent female leaders, along with 7 industry-focused career talks.
    * **Social Impact:** Spearheaded book donation drives, winter assistance programs for low-income families, and animal welfare initiatives.
    """)

st.divider()

# --- RESEARCH, ACADEMICS & AWARDS ---
st.header("🧪 Research, Academics & Honors")

tab_res, tab_awards = st.tabs(["📚 Social & Natural Sciences Research", "🏆 Competitions & MUN Honors"])

with tab_res:
    st.markdown("### Cultural & Academic Research")
    st.write("""
    * **Turkic Epics Cultural Study (2024–2025):** Stylistic and cultural research analyzing narrative frameworks and the evolution of cultural archetypes in the *Epic of Manas* and the *Satuq Bughra Khan Epic*.
    * **Shamanism and Modern Turkic Culture (4th International Natural Sciences Research Conference):** Paper presentation titled "The Effects of Ancient Turkic Shamanism on Modern Turkic Culture" presented within the scope of TÜBİTAK 2204-A.
    """)

with tab_awards:
    st.markdown("### Honors & Awards")
    st.write("""
    * **TALES Science Olympiads:** Ranked 8th in Turkey (National Award, Certificate of Excellence & Medal).
    * **Model United Nations (MUN):** Recipient of *Best Delegate* and *Outstanding Delegate* awards across MUNAAS24, DaytMUN24, MUNAAS25, and TRMUN25 conferences.
    """)

# --- FOOTER ---
st.divider()
st.caption("© 2026 Ege Berk Çınar | Built with Streamlit")
