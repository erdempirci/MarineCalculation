import streamlit as st
import math

def calculate_bilge_fire_ballast(L_m, B_m, D_m, p_fire_bar=3.5, ballast_vol_m3=500.0, ballast_hours=2.0):
    """
    SOLAS Reg. II-1 ve II-2 Standartlarına uygun Sintine, Yangın ve Balast hesaplama motoru.
    """
    # 1. SOLAS Sintine Ana Boru Çapı Hesabı
    d_bilge_calc_mm = 25.0 + (1.68 * math.sqrt(L_m * (B_m + D_m)))
    
    # Standart DN Çapına Yuvarlama
    dn_list = [40, 50, 65, 80, 100, 125, 150, 200, 250, 300]
    selected_dn_bilge = next((dn for dn in dn_list if dn >= d_bilge_calc_mm), 300)
    
    # Sintine Pompa Debisi (Min 2.0 m/s hız kısıtı ile)
    # Q = v * A * 3600
    area_bilge = (math.pi * ((selected_dn_bilge / 1000.0) ** 2)) / 4.0
    q_bilge_min_m3h = 2.0 * area_bilge * 3600.0
    
    # 2. Balast Pompa Kapasitesi
    q_ballast_m3h = ballast_vol_m3 / ballast_hours
    # Balast Boru Çapı (v = 2.0 m/s varsayımı ile)
    area_ballast = (q_ballast_m3h / 3600.0) / 2.0
    d_ballast_calc_mm = math.sqrt((4.0 * area_ballast) / math.pi) * 1000.0
    selected_dn_ballast = next((dn for dn in dn_list if dn >= d_ballast_calc_mm), 300)
    
    # 3. Yangın Sistemi Hesabı (SOLAS 2 Nozul + Hidrant Kayıpları)
    # İki pompanın paralel çalışması durumunda tasarım debisi
    q_fire_m3h = max(25.0, q_bilge_min_m3h * 0.8) # SOLAS min kısıtları
    area_fire = (q_fire_m3h / 3600.0) / 2.5 # Max 2.5 m/s hız
    d_fire_calc_mm = math.sqrt((4.0 * area_fire) / math.pi) * 1000.0
    selected_dn_fire = next((dn for dn in dn_list if dn >= d_fire_calc_mm), 300)
    
    return {
        "bilge_min_id_mm": round(d_bilge_calc_mm, 1),
        "bilge_recommended_dn": f"DN{selected_dn_bilge}",
        "bilge_pump_flow_m3h": round(q_bilge_min_m3h, 1),
        "ballast_pump_flow_m3h": round(q_ballast_m3h, 1),
        "ballast_recommended_dn": f"DN{selected_dn_ballast}",
        "fire_pump_flow_m3h": round(q_fire_m3h, 1),
        "fire_recommended_dn": f"DN{selected_dn_fire}",
        "fire_min_pressure_bar": p_fire_bar
    }

# --- STREAMLIT ARAYÜZ KODU ---
st.subheader("⚓ SOLAS Sintine, Yangın & Balast Sistem Tasarımı")

col_dim1, col_dim2, col_dim3 = st.columns(3)
with col_dim1:
    L_m = st.number_input("Gemi Kural Boyu L (m)", min_value=10.0, value=60.0, step=1.0)
    ballast_vol = st.number_input("Toplam Balast Hacmi (m³)", min_value=10.0, value=450.0, step=10.0)
with col_dim2:
    B_m = st.number_input("Gemi Genişliği B (m)", min_value=3.0, value=11.5, step=0.5)
    ballast_hrs = st.number_input("Hedef Balast Basma Süresi (Saat)", min_value=0.5, value=2.0, step=0.5)
with col_dim3:
    D_m = st.number_input("Kalıplı Derinlik D (m)", min_value=2.0, value=5.5, step=0.5)
    p_fire = st.number_input("Nozul / Yangın Basıncı (Bar)", min_value=2.7, value=3.5, step=0.1)

if st.button("🚀 Sistem Parametrelerini ve Pompa Kapasitelerini Hesapla", type="primary"):
    res = calculate_bilge_fire_ballast(L_m, B_m, D_m, p_fire, ballast_vol, ballast_hrs)
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("### 🟤 Sintine (Bilge) Devresi")
        st.write(f"**SOLAS Min. İç Çap:** `{res['bilge_min_id_mm']} mm`")
        st.write(f"**Önerilen Kolektör:** `{res['bilge_recommended_dn']}`")
        st.write(f"**Min. Pompa Kapasitesi:** `{res['bilge_pump_flow_m3h']} m³/h`")
        st.caption("📌 SOLAS Reg. II-1/21 Kuralına Uygundur.")
        
    with c2:
        st.markdown("### 🌊 Balast Devresi")
        st.write(f"**Hedef Süre:** `{ballast_hrs} Saat`")
        st.write(f"**Gerekli Pompa Debisi:** `{res['ballast_pump_flow_m3h']} m³/h`")
        st.write(f"**Önerilen Boru Çapı:** `{res['ballast_recommended_dn']}`")
        st.caption("📌 Akış hızı max 2.0 m/s olarak sınırlandırılmıştır.")
        
    with c3:
        st.markdown("### 🔴 Yangın (Fire Main) Devresi")
        st.write(f"**Yangın Pompa Debisi:** `{res['fire_pump_flow_m3h']} m³/h`")
        st.write(f"**Önerilen Hat Çapı:** `{res['fire_recommended_dn']}`")
        st.write(f"**Min. Güverte Basıncı:** `{res['fire_min_pressure_bar']} Bar`")
        st.caption("📌 Galvanizli boru min. et kalınlığı 4.0 mm olmalıdır.")
