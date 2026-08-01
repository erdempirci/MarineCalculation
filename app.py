# ==========================================
# GÜNCELLENMİŞ SOLAS SİNTİNE, YANGIN & BALAST FONKSİYONU
# ==========================================
def calculate_bilge_fire_ballast_v2(
    L_m: float, 
    B_m: float, 
    D_m: float, 
    ship_type: str, 
    gt_tonnage: float, 
    ballast_vol_m3: float, 
    target_hours: float
):
    # 1. SOLAS Sintine Ana Boru Çapı Hesabı: d = 25 + 1.68 * sqrt(L * (B + D))
    d_bilge_calc_mm = 25.0 + (1.68 * math.sqrt(L_m * (B_m + D_m)))
    
    dn_list = [40, 50, 65, 80, 100, 125, 150, 200, 250, 300]
    selected_dn_bilge = next((dn for dn in dn_list if dn >= d_bilge_calc_mm), 300)
    
    # Min 2.0 m/s hız kısıtı ile Sintine Pompa Debisi
    area_bilge = (math.pi * ((selected_dn_bilge / 1000.0) ** 2)) / 4.0
    q_bilge_min_m3h = 2.0 * area_bilge * 3600.0
    
    # 2. SOLAS Reg. II-2 Hidrant Basıncı Kuralları (Sabit Kriterler)
    if "Yolcu" in ship_type:
        p_hydrant_req = 4.0 if gt_tonnage >= 4000 else 3.0
    else: # Kargo / Yat / Genel
        p_hydrant_req = 2.7 if gt_tonnage >= 6000 else 2.5
        
    # Yangın Pompa Debisi (SOLAS Min Kriteri)
    q_fire_m3h = max(25.0, q_bilge_min_m3h * 0.8)
    area_fire = (q_fire_m3h / 3600.0) / 2.5 # Max 2.5 m/s
    d_fire_calc_mm = math.sqrt((4.0 * area_fire) / math.pi) * 1000.0
    selected_dn_fire = next((dn for dn in dn_list if dn >= d_fire_calc_mm), 300)

    # 3. Balast Sistemi & BWTS Uyum Kontrolü
    q_ballast_m3h = ballast_vol_m3 / target_hours if target_hours > 0 else 0
    area_ballast = (q_ballast_m3h / 3600.0) / 2.0 # Max 2.0 m/s
    d_ballast_calc_mm = math.sqrt((4.0 * area_ballast) / math.pi) * 1000.0
    selected_dn_ballast = next((dn for dn in dn_list if dn >= d_ballast_calc_mm), 300)

    return {
        "bilge_min_id_mm": round(d_bilge_calc_mm, 1),
        "bilge_recommended_dn": f"DN{selected_dn_bilge}",
        "bilge_pump_flow_m3h": round(q_bilge_min_m3h, 1),
        "hydrant_required_bar": p_hydrant_req,
        "fire_pump_flow_m3h": round(q_fire_m3h, 1),
        "fire_recommended_dn": f"DN{selected_dn_fire}",
        "ballast_pump_flow_m3h": round(q_ballast_m3h, 1),
        "ballast_recommended_dn": f"DN{selected_dn_ballast}",
        "bwts_min_capacity_req": round(q_ballast_m3h, 1) # BWTS bu debiyi karşılamalı
    }
