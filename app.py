import streamlit as st

# Sayfa Ayarları
st.set_page_config(
    page_title="Ege Berk Çınar | Portfolio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS (Göz Yormayan Modern Tema) ---
st.markdown("""
    <style>
    /* Main Background & Fonts */
    .main { background-color: #fafafa; }
    h1, h2, h3 { color: #111827; font-family: 'Inter', sans-serif; font-weight: 700; }
    p, li { color: #374151; font-size: 1.02rem; line-height: 1.6; }
    
    /* Custom Badge Styling */
    .badge-primary { background-color: #ebf5ff; color: #1e40af; padding: 4px 12px; border-radius: 9999px; font-weight: 600; font-size: 0.85rem; }
    .badge-success { background-color: #f0fdf4; color: #166534; padding: 4px 12px; border-radius: 9999px; font-weight: 600; font-size: 0.85rem; }
    .badge-warning { background-color: #fffbeb; color: #92400e; padding: 4px 12px; border-radius: 9999px; font-weight: 600; font-size: 0.85rem; }

    /* Clean Dividers */
    hr { border-top: 1px solid #e5e7eb; margin: 2rem 0; }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.title("Ege Berk Çınar")
    st.caption("AI, Sustainability & Innovation Researcher")
    st.markdown("📍 Aydın, Turkey")
    
    st.divider()
    
    # İletişim
    st.subheader("📫 Contact")
    st.markdown("✉️ cinaregeberk00@gmail.com")
    st.markdown("📞 +90 505 093 4509")
    st.markdown("[🔗 LinkedIn Profile](https://linkedin.com/in/egeberkcinar)")

    st.divider()

    # Yetenekler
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
    Yapay zeka, sürdürülebilirlik ve teknoloji odaklı sosyal girişimcilik ekseninde R&D projeleri geliştiren ve etki odaklı komüniteler kuran araştırmacı. 
    Ulusal/uluslararası alanda kabul görmüş havacılık-uzay yayınları, dereceye girmiş teknoloji girişimleri ve gençlik odaklı ekosistem projelerine liderlik etmektedir.
    """)

with col_head2:
    st.metric(label="Lise Mezuniyet Notu", value="98.5 / 100", delta="Ortaklar Fen Lisesi")

st.divider()

# --- ÖNE ÇIKAN BAŞARILAR (KPI CARDS) ---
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
    **FireGuard-1**, çok kaynaklı uydu verilerini yapay zeka modelleriyle harmanlayarak orman yangınlarını yayılmadan önce tespit ve tahmin eden bir erken uyarı sistemidir. 
    Proje, gerçek zamanlı risk değerlendirmesi ve hassas çevreleme takibi imkanı sunar.
    """)
    st.markdown("""
    * **Sunum Tipi:** 10 Dakikalık Sözlü Sunum (Oral Presentation)
    * **Sempozyum:** B4 — 33rd IAA Symposium on Small Satellite Missions
    * **İndeksleme:** SCOPUS & EI Compendex indeksli, DOI atamalı, IAF Digital Library ve Kongre Bildiriler Kitabı (ISSN).
    """)

with iac_r:
    st.info("""
    **Yayın Detayları**
    - **Oturum:** GTS.5
    - **Tarih:** 6 Ekim 2026
    - **Konum:** Hall 28, Antalya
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
        Hidrojel teknolojisi kullanarak mahsule özel gübre formülasyonunu optimize eden ve çiftçiler için tedarikçi kararlarını otomatikleştiren yapay zeka ajanı destekli sistem.
        
        * **COP31 Hazırlığı:** Birleşmiş Milletler İklim Değişikliği Konferansı'nda (COP31) ölçeklenebilir sürdürülebilir tarım çözümlerini sunmak üzere geliştirmeler sürdürülmektedir.
        * **Yarışmalar:** TEKNOFEST Tarım Teknolojileri kategorisinde aktif olarak yarışmaktadır.
        """)
    with t_col2:
        st.markdown("""<span class="badge-success">Aktif / Geliştirme</span>""", unsafe_allow_html=True)
        st.write("")
        st.write("• Yapay Zeka Ajanları")
        st.write("• Hidrojel Teknolojisi")
        st.write("• COP31 İklim Hedefleri")

# Venture 2: KarbonAT
with st.expander("🌱 KarbonAT | Sustainability Tech for Hospitality", expanded=True):
    k_col1, k_col2 = st.columns([2.5, 1])
    with k_col1:
        st.markdown("**Co-Founder** | 2024 - Present")
        st.write("""
        Turizm ve konaklama sektörü için geliştirilmiş yapay zeka destekli karbon ayak izi takibi ve sürdürülebilirlik yönetim sistemi.
        
        * **TEKNOFEST Başarısı:** Turizm Teknolojileri kategorisinde Türkiye geneli **Top 17 (Ulusal Finalist)**.
        * **Samsung Solve for Tomorrow:** Sürdürülebilir inovasyon ve teknik yaygınlaştırma odağıyla **Çeyrek Finalist (İlk 40 Proje)** seçildi.
        * **Saha Entegrasyonu:** Sistem entegrasyonu ve gerçek dünya verimliliğini doğrulamak için yaz dönemi pilot programları yürütülmektedir.
        """)
    with k_col2:
        st.markdown("""<span class="badge-warning">Pilot Uygulama</span>""", unsafe_allow_html=True)
        st.write("")
        st.write("• TEKNOFEST Top 17")
        st.write("• Samsung Solve Top 40")
        st.write("• LLM & Karbon Analitiği")

st.divider()

# --- LEADERSHIP & COMMUNITY ---
st.header("📣 Leadership & Ecosystem Building")

lead_col1, lead_col2 = st.columns(2)

with lead_col1:
    st.subheader("🚀 Vision Up!")
    st.markdown("**Founder** | Aydın, Turkey | 2025 – Present")
    st.write("""
    Aydın'da girişimcilik ve inovasyon kültürünü gençlik düzeyinde yaygınlaştırmak amacıyla kurulan topluluk.
    
    * Bölgesel atölyeler, etkinlikler ve inovasyon webinarlarına liderlik edilmektedir.
    * Gençlerin fikirlerini projeye dönüştürmelerini sağlayacak ekosistem altyapısı oluşturulmaktadır.
    """)

with lead_col2:
    st.subheader("🎓 Leadership Academy")
    st.markdown("**President** | 2022 – 2024")
    st.write("""
    Lise geneli 250+ öğrenciye ulaşan, 12 kişilik çekirdek ekibe sahip öğrenci liderliği organizasyonu.
    
    * **Düzenlenen Etkinlikler:** 8 üst düzey kadın liderin katıldığı *Dünya Kadınlar Günü İş Zirvesi*, 7 adet sektör odaklı kariyer söyleşisi.
    * **Sosyal Etki:** Kitap bağış kampanyaları, alt gelir grubundaki aileler için kış yardımı ve hayvan refahı projeleri.
    """)

st.divider()

# --- RESEARCH, ACADEMICS & AWARDS ---
st.header("🧪 Research, Academic & MUN Highlights")

tab_res, tab_awards = st.tabs(["📚 Sosyal & Fen Bilimleri Araştırmaları", "🏆 Yarışma ve MUN Dereceleri"])

with tab_res:
    st.markdown("### Kültür & Araştırma Projeleri")
    st.write("""
    * **Türk Destanları Kültür Araştırması (2024–2025):** *Manas Destanı* ve *Satuq Buğra Han Destanı* üzerine anlatısal çerçeveler ve kültürel arketiplerin evrimini inceleyen stilistik ve kültürel analiz makalesi/araştırması.
    * **Şamanizm ve Modern Türk Kültürü (4. Uluslararası Doğa Bilimleri Araştırma Konferansı):** TÜBİTAK 2204-A kapsamında sunulan "Eski Türk İnancı Şamanizmin Modern Türk Kültürüne Etkileri" başlıklı bildiri sunumu.
    """)

with tab_awards:
    st.markdown("### Dereceler & Ödüller")
    st.write("""
    * **TALES Bilim Olimpiyatları:** Türkiye 8.si (Ulusal Derece ve Başarı Sertifikası / Madalya).
    * **Model United Nations (MUN):** MUNAAS24, DaytMUN24, MUNAAS25 ve TRMUN25 konferanslarında *Best Delegate* ve *Outstanding Delegate* ödülleri.
    """)

# --- FOOTER ---
st.divider()
st.caption("© 2026 Ege Berk Çınar | Built with Streamlit")
