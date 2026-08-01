import streamlit as st
import math
from typing import Dict, List, Any, Optional

# ==========================================
# STREAMLIT SAYFA AYARI
# ==========================================
st.set_page_config(page_title="Gemi İnşa Mekanik Tasarım & Donatım Modülü", layout="wide", page_icon="⚓")

# ==========================================
# MEKANİK BORULAMA SEÇİM MOTORU (PipeSelectionEngine)
# ==========================================
class PipeSelectionEngine:
    PIPE_CATALOG: Dict[str, Dict[str, Any]] = {
        "CuNi_90_10": {
            "name": "Bakır-Nikel (CuNi10Fe1.6Mn - DIN 86019)",
            "allowable_stress_MPa": 68.0,
            "corrosion_allowance_mm": 0.5,
            "base_min_thickness_mm": 1.5,
            "sizes": {
                25:  {"OD": 30.0,  "schedules": {"DIN 86019 Std (1.5mm)": 1.5, "DIN 86019 Heavy (2.0mm)": 2.0}},
                32:  {"OD": 38.0,  "schedules": {"DIN 86019 Std (1.5mm)": 1.5, "DIN 86019 Heavy (2.0mm)": 2.0}},
                40:  {"OD": 44.5,  "schedules": {"DIN 86019 Std (1.5mm)": 1.5, "DIN 86019 Heavy (2.0mm)": 2.0}},
                50:  {"OD": 57.0,  "schedules": {"DIN 86019 Std (1.5mm)": 1.5, "DIN 86019 Heavy (2.0mm)": 2.0}},
                65:  {"OD": 76.1,  "schedules": {"DIN 86019 Std (2.0mm)": 2.0, "DIN 86019 Heavy (2.5mm)": 2.5}},
                80:  {"OD": 88.9,  "schedules": {"DIN 86019 Std (2.0mm)": 2.0, "DIN 86019 Heavy (2.5mm)": 2.5}},
                100: {"OD": 108.0, "schedules": {"DIN 86019 Std (2.5mm)": 2.5, "DIN 86019 Heavy (3.0mm)": 3.0}},
                125: {"OD": 133.0, "schedules": {"DIN 86019 Std (2.5mm)": 2.5, "DIN 86019 Heavy (3.0mm)": 3.0}},
                150: {"OD": 159.0, "schedules": {"DIN 86019 Std (2.5mm)": 2.5, "DIN 86019 Heavy (3.0mm)": 3.0}},
                200: {"OD": 219.1, "schedules": {"DIN 86019 Std (3.0mm)": 3.0, "DIN 86019 Heavy (4.0mm)": 4.0}},
                250: {"OD": 267.0, "schedules": {"DIN 86019 Std (3.0mm)": 3.0, "DIN 86019 Heavy (4.0mm)": 4.0}},
                300: {"OD": 323.9, "schedules": {"DIN 86019 Std (4.0mm)": 4.0, "DIN 86019 Heavy (4.5mm)": 4.5}},
            }
        },
        "Carbon_Steel_Galv": {
            "name": "Galvanizli / Dikişsiz Karbon Çeliği (ASTM A106 Gr.B / EN 10216-2 P235GH)",
            "allowable_stress_MPa": 102.0,
            "corrosion_allowance_mm": 1.0,
            "base_min_thickness_mm": 3.6,
            "sizes": {
                25:  {"OD": 33.7,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40 / STD (3.38mm)": 3.38, "SCH 80 / XS (4.55mm)": 4.55}},
                32:  {"OD": 42.4,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40 / STD (3.56mm)": 3.56, "SCH 80 / XS (4.85mm)": 4.85}},
                40:  {"OD": 48.3,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40 / STD (3.68mm)": 3.68, "SCH 80 / XS (5.08mm)": 5.08}},
                50:  {"OD": 60.3,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40 / STD (3.91mm)": 3.91, "SCH 80 / XS (5.54mm)": 5.54}},
                65:  {"OD": 76.1,  "schedules": {"SCH 10S (3.05mm)": 3.05, "SCH 40 / STD (5.16mm)": 5.16, "SCH 80 / XS (7.01mm)": 7.01}},
                80:  {"OD": 88.9,  "schedules": {"SCH 10S (3.05mm)": 3.05, "SCH 40 / STD (5.49mm)": 5.49, "SCH 80 / XS (7.62mm)": 7.62}},
                100: {"OD": 114.3, "schedules": {"SCH 10S (3.05mm)": 3.05, "SCH 40 / STD (6.02mm)": 6.02, "SCH 80 / XS (8.56mm)": 8.56}},
                125: {"OD": 139.7, "schedules": {"SCH 10S (3.40mm)": 3.40, "SCH 40 / STD (6.55mm)": 6.55, "SCH 80 / XS (9.52mm)": 9.52}},
                150: {"OD": 168.3, "schedules": {"SCH 10S (3.40mm)": 3.40, "SCH 40 / STD (7.11mm)": 7.11, "SCH 80 / XS (10.97mm)": 10.97}},
                200: {"OD": 219.1, "schedules": {"SCH 10S (3.76mm)": 3.76, "SCH 40 / STD (8.18mm)": 8.18, "SCH 80 / XS (12.70mm)": 12.70}},
                250: {"OD": 273.0, "schedules": {"SCH 10S (4.19mm)": 4.19, "SCH 40 / STD (9.27mm)": 9.27, "SCH 80 / XS (15.09mm)": 15.09}},
                300: {"OD": 323.9, "schedules": {"SCH 10S (4.57mm)": 4.57, "SCH 40 / STD (10.31mm)": 10.31, "SCH 80 / XS (17.48mm)": 17.48}},
            }
        },
        "Stainless_316L": {
            "name": "Paslanmaz Çelik (AISI 316L / ASME B36.19M)",
            "allowable_stress_MPa": 115.0,
            "corrosion_allowance_mm": 0.0,
            "base_min_thickness_mm": 2.5,
            "sizes": {
                25:  {"OD": 33.4,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40S / STD (3.38mm)": 3.38, "SCH 80S / XS (4.55mm)": 4.55}},
                32:  {"OD": 42.2,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40S / STD (3.56mm)": 3.56, "SCH 80S / XS (4.85mm)": 4.85}},
                40:  {"OD": 48.3,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40S / STD (3.68mm)": 3.68, "SCH 80S / XS (5.08mm)": 5.08}},
                50:  {"OD": 60.3,  "schedules": {"SCH 10S (2.77mm)": 2.77, "SCH 40S / STD (3.91mm)": 3.91, "SCH 80S / XS (5.54mm)": 5.54}},
                65:  {"OD": 73.0,  "schedules": {"SCH 10S (3.05mm)": 3.05, "SCH 40S / STD (5.16mm)": 5.16, "SCH 80S / XS (7.01mm)": 7.01}},
                80:  {"OD": 88.9,  "schedules": {"SCH 10S (3.05mm)": 3.05, "SCH 40S / STD (5.49mm)": 5.49, "SCH 80S / XS (7.62mm)": 7.62}},
                100: {"OD": 114.3, "schedules": {"SCH 10S (3.05mm)": 3.05, "SCH 40S / STD (6.02mm)": 6.02, "SCH 80S / XS (8.56mm)": 8.56}},
                125: {"OD": 141.3, "schedules": {"SCH 10S (3.40mm)": 3.40, "SCH 40S / STD (6.55mm)": 6.55, "SCH 80S / XS (9.52mm)": 9.52}},
                150: {"OD": 168.3, "schedules": {"SCH 10S (3.40mm)": 3.40, "SCH 40S / STD (7.11mm)": 7.11, "SCH 80S / XS (10.97mm)": 10.97}},
                200: {"OD": 219.1, "schedules": {"SCH 10S (3.76mm)": 3.76, "SCH 40S / STD (8.18mm)": 8.18, "SCH 80S / XS (12.70mm)": 12.70}},
                250: {"OD": 273.0, "schedules": {"SCH 10S (4.19mm)": 4.19, "SCH 40S / STD (9.27mm)": 9.27, "SCH 80S / XS (15.09mm)": 15.09}},
                300: {"OD": 323.9, "schedules": {"SCH 10S (4.57mm)": 4.57, "SCH 40S / STD (10.31mm)": 10.31, "SCH 80S / XS (17.48mm)": 17.48}},
            }
        },
        "GRE_GRP_Composite": {
            "name": "GRE / GRP Kompozit Plastik Boru (Fire-Resistant / Marine)",
            "allowable_stress_MPa": 80.0,
            "corrosion_allowance_mm": 0.0,
            "base_min_thickness_mm": 3.5,
            "sizes": {
                25:  {"OD": 33.0,  "schedules": {"SDR 11 Standard (3.0mm)": 3.0}},
                32:  {"OD": 42.0,  "schedules": {"SDR 11 Standard (3.0mm)": 3.0}},
                40:  {"OD": 48.0,  "schedules": {"SDR 11 Standard (3.0mm)": 3.0}},
                50:  {"OD": 60.0,  "schedules": {"SDR 11 Standard (3.5mm)": 3.5}},
                65:  {"OD": 73.0,  "schedules": {"SDR 11 Standard (3.5mm)": 3.5}},
                80:  {"OD": 89.0,  "schedules": {"SDR 11 Standard (4.0mm)": 4.0}},
                100: {"OD": 114.0, "schedules": {"SDR 11 Standard (4.5mm)": 4.5}},
                125: {"OD": 140.0, "schedules": {"SDR 11 Standard (5.0mm)": 5.0}},
                150: {"OD": 168.0, "schedules": {"SDR 11 Standard (5.5mm)": 5.5}},
                200: {"OD": 219.0, "schedules": {"SDR 11 Standard (6.5mm)": 6.5}},
                250: {"OD": 273.0, "schedules": {"SDR 11 Standard (7.5mm)": 7.5}},
                300: {"OD": 324.0, "schedules": {"SDR 11 Standard (8.5mm)": 8.5}},
            }
        }
    }

    SYSTEM_RULES: Dict[str, Dict[str, Any]] = {
        "deniz_suyu": {
            "label": "Deniz Suyu Soğutma / Yangın / Balast",
            "materials": {
                "CuNi_90_10": {"v_min": 1.0, "v_max": 2.0, "note": "Erozyon korozyonu riski (Max 2.0 m/s)"},
                "GRE_GRP_Composite": {"v_min": 1.5, "v_max": 3.5, "note": "Klas onaylı yangın geciktirici kompozit plastik boru"},
                "Stainless_316L": {"v_min": 2.5, "v_max": 4.5, "note": "Durgun suda pit korozyonu riski (Yüksek hız önerilir)"},
                "Carbon_Steel_Galv": {"v_min": 1.2, "v_max": 2.5, "note": "Galvanizli veya özel kaplamalı dikişsiz çelik"}
            }
        },
        "tatli_su": {
            "label": "Tatlı Su Soğutma (LT / HT)",
            "materials": {
                "Carbon_Steel_Galv": {"v_min": 1.2, "v_max": 3.0, "note": "Galvanizli karbon çeliği standart seçim"},
                "Stainless_316L": {"v_min": 1.5, "v_max": 3.5, "note": "Uzun ömürlü, korozyonsuz hatlar"},
                "GRE_GRP_Composite": {"v_min": 1.5, "v_max": 3.0, "note": "Hafiflik ve korozyonsuz yapı sağlayan kompozit plastik"}
            }
        },
        "yakit_transfer": {
            "label": "Yakıt Transfer (MGO / HFO)",
            "materials": {
                "Carbon_Steel_Galv": {"v_min": 1.0, "v_max": 2.0, "note": "Sadece dikişsiz çelik (Bakır ve alüminyum alaşımları yasaktır)"}
            }
        },
        "sintine_emme": {
            "label": "Sintine Emme Hatları",
            "materials": {
                "Carbon_Steel_Galv": {"v_min": 2.0, "v_max": 2.5, "note": "Partikül çökmesini önlemek için min. hız 2.0 m/s"},
                "GRE_GRP_Composite": {"v_min": 2.0, "v_max": 3.0, "note": "Klas onaylı, basınca dayanıklı sert plastik"}
            }
        }
    }

    @classmethod
    def calculate(cls, system_key: str, flow_rate_m3h: float, pressure_bar: float, klas_name: str = "Klas") -> Dict[str, Any]:
        if system_key not in cls.SYSTEM_RULES:
            return {"error": True, "message": f"Hata: '{system_key}' tanımlı değil."}

        system = cls.SYSTEM_RULES[system_key]
        Q = flow_rate_m3h / 3600.0
        recommendations = []

        for mat_key, limits in system["materials"].items():
            if mat_key not in cls.PIPE_CATALOG:
                continue

            mat_info = cls.PIPE_CATALOG[mat_key]
            v_min = limits["v_min"]
            v_max = limits["v_max"]

            id_min_mm = math.sqrt((4 * Q) / (math.pi * v_max)) * 1000
            id_max_mm = math.sqrt((4 * Q) / (math.pi * v_min)) * 1000

            selected_dn: Optional[int] = None
            selected_od: float = 0.0
            selected_wt: float = 0.0
            selected_sch_name: str = ""
            actual_v: float = 0.0
            req_wt_min: float = 0.0

            for dn, specs in sorted(mat_info["sizes"].items()):
                od = specs["OD"]
                sigma = mat_info["allowable_stress_MPa"]
                c = mat_info["corrosion_allowance_mm"]

                t_calc = ((pressure_bar * od) / (20.0 * sigma + pressure_bar)) + c
                t_req = max(t_calc, mat_info["base_min_thickness_mm"])

                found_match = False
                for sch_name, wt in specs["schedules"].items():
                    id_actual = od - (2.0 * wt)
                    if id_actual <= 0:
                        continue
                    area_m2 = (math.pi * (id_actual / 1000.0) ** 2) / 4.0
                    v_act = Q / area_m2

                    if v_min <= v_act <= v_max:
                        if wt >= t_req:
                            selected_dn = dn
                            selected_od = od
                            selected_wt = wt
                            selected_sch_name = sch_name
                            actual_v = v_act
                            req_wt_min = t_req
                            found_match = True
                            break

                if found_match:
                    break

            if selected_dn:
                klas_note_full = (
                    f"{klas_name} Kriteri: Tasarım hızı {v_min}-{v_max} m/s aralığında olmalıdır. "
                    f"DN{selected_dn} borusu için basınca göre gerekli min. et kalınlığı t_min = {req_wt_min:.2f} mm'dir. "
                    f"Önerilen et kalınlığı ({selected_sch_name}: {selected_wt} mm) şartı karşılamaktadır. "
                    f"({limits['note']})"
                )
            else:
                klas_note_full = f"{klas_name} Kriteri: Hız aralığı {v_min}-{v_max} m/s. Bu debide standart katalog dışı özel çap/SCH gereklidir."

            recommendations.append({
                "material_key": mat_key,
                "material_name": mat_info["name"],
                "velocity_limits_m_s": {"min": v_min, "max": v_max},
                "calculated_id_range_mm": [round(id_min_mm, 1), round(id_max_mm, 1)],
                "recommended_dn": f"DN{selected_dn}" if selected_dn else "ÖZEL_ÇAP",
                "recommended_schedule": selected_sch_name if selected_dn else "-",
                "pipe_od_mm": selected_od,
                "pipe_wt_mm": selected_wt,
                "actual_velocity_m_s": round(actual_v, 2) if selected_dn else None,
                "min_req_thickness_mm": round(req_wt_min, 2) if selected_dn else None,
                "is_pressure_valid": (selected_wt >= req_wt_min) if selected_dn else False,
                "klas_note": klas_note_full
            })

        return {
            "error": False,
            "system_key": system_key,
            "system_label": system["label"],
            "input_flow_m3h": flow_rate_m3h,
            "input_pressure_bar": pressure_bar,
            "recommendations": recommendations
        }


# ==========================================
# ANA TAB YAPISI (3 SEKME)
# ==========================================
st.title("⚓ Gemi İnşa Mekanik Tasarım & Donatım Modülü v4.2")

tab1, tab2, tab3 = st.tabs([
    "🤖 Otomatik Klas Boru & Malzeme Önerici", 
    "🌡️ Gelişmiş Heat Exchanger (Eşanjör) Modülü",
    "⚓ LR / SOLAS Sintine, Balast & Yangın Sistem Tasarımı"
])

# ==========================================
# SEKME 1: OTOMATİK KLAS BORU & MALZEME ÖNERİCİ
# ==========================================
with tab1:
    st.header("🤖 Otomatik Klas Boru, Çap, Schedule & Malzeme Öneri Motoru")
    st.markdown("P&ID Tasarımı için debi ve basınca göre Klas onaylı **tüm malzeme alternatiflerini (SCH40/SCH80 dahil)** ve minimum et kalınlıklarını otomatik hesaplar.")

    col_inp1, col_inp2, col_inp3, col_inp4 = st.columns(4)
    with col_inp1:
        sys_key = st.selectbox("1. Sistem Devresi", options=list(PipeSelectionEngine.SYSTEM_RULES.keys()), 
                               format_func=lambda x: PipeSelectionEngine.SYSTEM_RULES[x]["label"])
    with col_inp2:
        flow_input = st.number_input("2. Tasarım Debisi (m³/h)", min_value=1.0, value=120.0, step=5.0)
    with col_inp3:
        press_input = st.number_input("3. Çalışma Basıncı (Bar)", min_value=1.0, value=6.0, step=1.0)
    with col_inp4:
        klas_org = st.selectbox("4. Klas Kuruluşu", ["Lloyd's Register (LR)", "DNV", "RINA", "Bureau Veritas (BV)"])

    st.divider()

    if st.button(f"⚡ Otomatik {klas_org} Malzeme & Çap Önerilerini Hesapla", type="primary"):
        calc_result = PipeSelectionEngine.calculate(sys_key, flow_input, press_input, klas_name=klas_org)

        if not calc_result["error"]:
            st.subheader(f"📊 {calc_result['system_label']} - {klas_org} Analiz Sonuçları")
            
            for item in calc_result["recommendations"]:
                with st.expander(f"🔹 Malzeme Seçeneği: {item['material_name']}", expanded=True):
                    res_col1, res_col2, res_col3 = st.columns(3)
                    with res_col1:
                        st.write(f"**Klas Hız Sınırı:** {item['velocity_limits_m_s']['min']} - {item['velocity_limits_m_s']['max']} m/s")
                        st.write(f"**Teorik İç Çap Aralığı:** {item['calculated_id_range_mm'][0]} - {item['calculated_id_range_mm'][1]} mm")
                    with res_col2:
                        st.write(f"**Önerilen DN Çapı:** `{item['recommended_dn']}`")
                        st.write(f"**Önerilen Schedule / Norm:** `{item['recommended_schedule']}`")
                        st.write(f"**Standart Çap x Kalınlık:** Ø{item['pipe_od_mm']} x {item['pipe_wt_mm']} mm")
                    with res_col3:
                        st.write(f"**Gerçekleşen Akış Hızı:** {item['actual_velocity_m_s']} m/s")
                        st.write(f"**Gerekli Min. Et Kalınlığı (t_min):** `{item['min_req_thickness_mm']} mm`")
                        status = "✅ UYGUN (Basınca Dayanıklı)" if item['is_pressure_valid'] else "❌ YETERSİZ"
                        st.write(f"**Basınç Dayanım Onayı:** {status}")
                    
                    st.info(f"📌 **{klas_org} Notu ve Kriteri:** {item['klas_note']}")

# ==========================================
# SEKME 2: GELİŞMİŞ HEAT EXCHANGER (EŞANJÖR) MODÜLÜ
# ==========================================
with tab2:
    st.header("🌡️ Eşanjör Termal Hesaplama & Basınç Düşümü Modülü")
    st.markdown("Deniz suyu, tatlı su, glikol ve termal yağ akışkan parametreleri ve formülleri ile birebir uyumludur.")

    FLUID_DB = {
        "Deniz Suyu (Seawater)": {"density": 1025.0, "cp": 3.970},
        "Tatlı Su (Freshwater)": {"density": 1000.0, "cp": 4.173},
        "Etilen Glikol (%50 Ethylene Glycol)": {"density": 1097.0, "cp": 2.360},
        "Termal Yağ (Thermal Oil)": {"density": 770.0, "cp": 2.500},
        "Özel Akışkan (Custom)": {"density": 1000.0, "cp": 4.180}
    }

    he_mode = st.radio("Hesaplama Modu Seçin", [
        "1. Tek Akışkan Kapasite ($Q$) ve Çıkış Sıcaklığı ($T_{out}$) Hesabı",
        "2. İki Akışkanlı Eşanjör Isı Dengesi & LMTD Hesabı",
        "3. Basınç Düşümü ($\Delta P$) ve Net Kapasite Kaybı Hesabı"
    ])

    st.divider()

    if "1." in he_mode:
        st.subheader("1. Tek Akışkan Termal Kapasite Dengesi")
        col_f1, col_f2 = st.columns(2)

        with col_f1:
            fluid_choice = st.selectbox("Akışkan Tipi", list(FLUID_DB.keys()))
            default_rho = FLUID_DB[fluid_choice]["density"]
            default_cp = FLUID_DB[fluid_choice]["cp"]

            rho = st.number_input("Yoğunlık ρ (kg/m³)", value=default_rho)
            cp = st.number_input("Özgül Isı Kapasitesi Cp (kJ/kg·K)", value=default_cp)
            flow_m3h = st.number_input("Hacimsel Debi (m³/h)", value=120.0, step=5.0)

        with col_f2:
            calc_target = st.radio("Hesaplanacak Değer", ["Kapasite (kW) Hesapla", "Çıkış Sıcaklığı (°C) Hesapla"])
            t_in = st.number_input("Giriş Sıcaklığı (°C)", value=45.0)

            if "Kapasite" in calc_target:
                t_out = st.number_input("Çıkış Sıcaklığı (°C)", value=32.0)
                if st.button("🔥 Termal Kapasiteyi Hesapla", type="primary"):
                    m_dot = (flow_m3h * rho) / 3600.0
                    q_kw = m_dot * cp * abs(t_in - t_out)
                    st.success(f"**Hesaplanan Termal Yük (Q):** `{q_kw:.2f} kW`")
                    st.info(f"Kütlesel Debi: `{m_dot:.2f} kg/s` | ΔT: `{abs(t_in - t_out):.1f} °C`")
            else:
                q_input = st.number_input("Termal Yük (kW)", value=890.0)
                is_cooling = st.checkbox("Soğutma Devresi (Sıcaklık düşecek)", value=True)
                if st.button("🌡️ Çıkış Sıcaklığını Hesapla", type="primary"):
                    m_dot = (flow_m3h * rho) / 3600.0
                    delta_t = q_input / (m_dot * cp)
                    t_out_calc = t_in - delta_t if is_cooling else t_in + delta_t
                    st.success(f"**Hesaplanan Çıkış Sıcaklığı ($T_{{out}}$):** `{t_out_calc:.2f} °C`")
                    st.info(f"Sıcaklık Değişimi ΔT: `{delta_t:.2f} °C`")

    elif "2." in he_mode:
        st.subheader("2. İki Akışkanlı Eşanjör Isı Dengesi & LMTD")
        col_hot, col_cold = st.columns(2)

        with col_hot:
            st.markdown("### 🔥 Sıcak Akışkan Devresi (Hot Side)")
            hot_fluid = st.selectbox("Sıcak Akışkan", list(FLUID_DB.keys()), index=1)
            hot_flow = st.number_input("Sıcak Akışkan Debisi (m³/h)", value=142.45)
            hot_tin = st.number_input("Sıcak Giriş $T_{h,in}$ (°C)", value=45.0)
            hot_tout = st.number_input("Sıcak Çıkış $T_{h,out}$ (°C)", value=61.3)
            hot_rho = FLUID_DB[hot_fluid]["density"]
            hot_cp = FLUID_DB[hot_fluid]["cp"]

        with col_cold:
            st.markdown("### ❄️ Soğuk Akışkan Devresi (Cold Side)")
            cold_fluid = st.selectbox("Soğuk Akışkan", list(FLUID_DB.keys()), index=0)
            cold_flow = st.number_input("Soğuk Akışkan Debisi (m³/h)", value=210.0)
            cold_tin = st.number_input("Soğuk Giriş $T_{c,in}$ (°C)", value=39.0)
            cold_tout = st.number_input("Soğuk Çıkış $T_{c,out}$ (°C)", value=51.0)
            cold_rho = FLUID_DB[cold_fluid]["density"]
            cold_cp = FLUID_DB[cold_fluid]["cp"]

        if st.button("⚖️ Isı Dengesi ve LMTD Hesapla", type="primary"):
            m_hot = (hot_flow * hot_rho) / 3600.0
            q_hot = m_hot * hot_cp * abs(hot_tin - hot_tout)

            m_cold = (cold_flow * cold_rho) / 3600.0
            q_cold = m_cold * cold_cp * abs(cold_tout - cold_tin)

            dt1 = hot_tin - cold_tout
            dt2 = hot_tout - cold_tin

            if dt1 > 0 and dt2 > 0 and dt1 != dt2:
                lmtd = (dt1 - dt2) / math.log(dt1 / dt2)
            else:
                lmtd = (dt1 + dt2) / 2.0

            st.markdown(f"**Sıcak Devre Kapasitesi ($Q_{{hot}}$):** `{q_hot:.2f} kW`")
            st.markdown(f"**Soğuk Devre Kapasitesi ($Q_{{cold}}$):** `{q_cold:.2f} kW`")
            st.success(f"**Logaritmik Ortalama Sıcaklık Farkı (LMTD):** `{lmtd:.2f} °C`")

    else:
        st.subheader("3. Basınç Düşümü ($\Delta P$) Kapasite Düzeltmesi")
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            q_gross = st.number_input("Eşanjör Brüt Termal Kapasitesi (kW)", value=1545.97)
            dp_kpa = st.number_input("Basınç Düşümü $\Delta P$ (kPa)", value=90.9)
        with col_p2:
            q_net = q_gross * (1.0 - (dp_kpa / 1000.0))
            loss_kw = q_gross - q_net
            st.metric("Net Termal Kapasite (kW)", f"{q_net:.2f} kW", delta=f"-{loss_kw:.2f} kW Kayıp")

# ==========================================
# SEKME 3: LR RULES SSC SİNTİNE, BALAST & YANGIN TASARIMI
# ==========================================
with tab3:
    st.header("⚓ LR Rules SSC & SOLAS Sintine, Yangın & Balast Tasarımı")
    st.markdown("Lloyd's Register (LR Rules SSC, Pt. 15, Ch. 2) standartlarına göre Main Bilge Line, Branch Bilge Suction Pipes, Bilge Pump ve SOLAS Yangın Pompası Oranları.")

    def calculate_lr_bilge_fire_ballast(
        L_m: float, 
        B_m: float, 
        D_m: float, 
        C_m: float, 
        ship_type: str, 
        gt_tonnage: float, 
        ballast_vol_m3: float, 
        target_hours: float
    ):
        dn_list = [40, 50, 65, 80, 100, 125, 150, 200, 250, 300]

        # 1. MAIN BILGE LINE (LR Rules SSC, Pt 15, Ch 2, Sec 7, par. 7.1.1)
        d_M_calc = 25.0 + 1.68 * math.sqrt(L_m * (B_m + D_m))
        selected_dn_main = next((dn for dn in dn_list if dn >= d_M_calc), 300)

        # 2. BRANCH BILGE SUCTION PIPES (LR Rules SSC, Pt 15, Ch 2, Sec 15, par. 15.12.2)
        d_b_calc = 2.15 * math.sqrt(C_m * (B_m + D_m)) + 25.0
        selected_dn_branch = next((dn for dn in dn_list if dn >= d_b_calc), 300)

        # 3. CAPACITY OF BILGE PUMP (LR Rules SSC, Pt 15, Ch 2, Sec 8, par. 8.3.2)
        q_bilge_calc_m3h = 0.00575 * (d_M_calc ** 2)
        selected_bilge_pump_m3h = math.ceil(q_bilge_calc_m3h / 5.0) * 5.0

        # 4. SOLAS Reg. II-2 & LR YANGIN POMPASI ORANI KURALI
        # Kural: Her bir yangın pompasının kapasitesi, Sintine Pompasının %80'inden küçük olamaz ve min 25 m3/h olmalıdır.
        q_fire_min_by_rule = max(25.0, 0.80 * selected_bilge_pump_m3h)
        selected_fire_pump_m3h = math.ceil(q_fire_min_by_rule / 5.0) * 5.0

        if "Yolcu" in ship_type:
            p_hydrant_req = 4.0 if gt_tonnage >= 4000 else 3.0
        else:
            p_hydrant_req = 2.7 if gt_tonnage >= 6000 else 2.5
            
        area_fire = (selected_fire_pump_m3h / 3600.0) / 2.5
        d_fire_calc_mm = math.sqrt((4.0 * area_fire) / math.pi) * 1000.0
        selected_dn_fire = next((dn for dn in dn_list if dn >= d_fire_calc_mm), 300)

        # 5. BALAST SİSTEMİ
        q_ballast_m3h = ballast_vol_m3 / target_hours if target_hours > 0 else 0
        area_ballast = (q_ballast_m3h / 3600.0) / 2.0
        d_ballast_calc_mm = math.sqrt((4.0 * area_ballast) / math.pi) * 1000.0
        selected_dn_ballast = next((dn for dn in dn_list if dn >= d_ballast_calc_mm), 300)

        return {
            "d_M_calc": round(d_M_calc, 2),
            "dn_main": f"DN{selected_dn_main}",
            "d_b_calc": round(d_b_calc, 2),
            "dn_branch": f"DN{selected_dn_branch}",
            "q_bilge_calc": round(q_bilge_calc_m3h, 2),
            "selected_bilge_pump": selected_bilge_pump_m3h,
            "q_fire_min_rule": round(q_fire_min_by_rule, 2),
            "selected_fire_pump": selected_fire_pump_m3h,
            "hydrant_required_bar": p_hydrant_req,
            "fire_recommended_dn": f"DN{selected_dn_fire}",
            "ballast_pump_flow_m3h": round(q_ballast_m3h, 1),
            "ballast_recommended_dn": f"DN{selected_dn_ballast}"
        }

    st.subheader("📋 Gemi Boyutları & Kompartıman Girdileri")
    col_s1, col_s2, col_s3 = st.columns(3)
    with col_s1:
        ship_type = st.selectbox("Gemi Tipi / Sınıfı", ["Kargo Gemisi / Ticari / Yat", "Yolcu Gemisi (Passenger Ship)"])
        L_m = st.number_input("Gemi Kural Boyu L (m)", min_value=10.0, value=60.0, step=1.0)
        C_m = st.number_input("En Uzun Sintine Kompartıman Boyu C (m)", min_value=1.0, value=15.0, step=1.0)

    with col_s2:
        gt_tonnage = st.number_input("Gros Tonaj (GT)", min_value=100.0, value=2500.0, step=100.0)
        B_m = st.number_input("Gemi Genişliği B (m)", min_value=3.0, value=11.5, step=0.5)
        ballast_vol = st.number_input("Toplam Balast Hacmi (m³)", min_value=10.0, value=450.0, step=10.0)

    with col_s3:
        D_m = st.number_input("Kalıplı Derinlik D (m)", min_value=2.0, value=5.5, step=0.5)
        ballast_hrs = st.number_input("Hedef Balast Süresi (Saat)", min_value=0.5, value=2.0, step=0.5)

    st.divider()

    if st.button("🚀 LR Rules SSC Hesaplamalarını Çalıştır", type="primary"):
        res = calculate_lr_bilge_fire_ballast(L_m, B_m, D_m, C_m, ship_type, gt_tonnage, ballast_vol, ballast_hrs)
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("### 🟤 Sintine (Bilge System)")
            st.write(f"**Main Bilge Line ($d_M$):** `{res['d_M_calc']} mm` $\Rightarrow$ `{res['dn_main']}`")
            st.caption("📌 LR Rules SSC, Pt. 15, Ch. 2, Sec. 7, par. 7.1.1")
            
            st.write(f"**Branch Bilge Suction ($d_b$):** `{res['d_b_calc']} mm` $\Rightarrow$ `{res['dn_branch']}`")
            st.caption("📌 LR Rules SSC, Pt. 15, Ch. 2, Sec. 15, par. 15.12.2")
            
            st.write(f"**Hesaplanan Sintine Debisi ($Q$):** `{res['q_bilge_calc']} m³/h`")
            st.write(f"**Seçilen Sintine Pompa Kapasitesi:** `{res['selected_bilge_pump']} m³/h`")
            st.caption("📌 LR Rules SSC, Pt. 15, Ch. 2, Sec. 8, par. 8.3.2 ($Q = 0.00575 \\cdot d_M^2$)")

        with c2:
            st.markdown("### 🔴 Yangın (Fire Main) Devresi")
            st.write(f"**SOLAS Min. Yangın Pompa Debisi (%80 Q_sintine):** `{res['q_fire_min_rule']} m³/h`")
            st.write(f"**Seçilen Yangın Pompa Kapasitesi:** `{res['selected_fire_pump']} m³/h`")
            st.write(f"**Önerilen Yangın Hattı Çapı:** `{res['fire_recommended_dn']}`")
            st.write(f"**Min. Hidrant Basıncı:** `{res['hydrant_required_bar']} Bar`")
            st.caption("📌 SOLAS Reg. II-2: $Q_{\\text{yangin}} \\ge 0.80 \\cdot Q_{\\text{sintine}}$ ve min 25 m³/h.")

        with c3:
            st.markdown("### 🌊 Balast Devresi")
            st.write(f"**Hedef Süre:** `{ballast_hrs} Saat`")
            st.write(f"**Gerekli Balast Pompa Debisi:** `{res['ballast_pump_flow_m3h']} m³/h`")
            st.write(f"**Önerilen Boru Çapı:** `{res['ballast_recommended_dn']}`")
            st.caption("📌 Max 2.0 m/s hız sınırına göredir.")
