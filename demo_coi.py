"""
DEMO: Herramienta Cost of Inaction
===================================
Prototipo demostrativo para Longevity Partners
Desarrollado por: Javier González Castillo

Para ejecutar:
1. Instalar dependencias: pip install streamlit pandas numpy plotly openpyxl
2. Ejecutar: streamlit run demo_coi.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import io

# ============================================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================================
st.set_page_config(
    page_title="Cost of Inaction | Demo",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# ESTILOS CSS PERSONALIZADOS
# ============================================================
st.markdown("""
<style>
    /* Tipografía y colores */
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
    }
    
    /* Header principal */
    .main-header {
        background: linear-gradient(135deg, #1a3a2f 0%, #2d5a47 100%);
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
    }
    
    .main-header h1 {
        color: white;
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .main-header p {
        color: #a0c4b8;
        font-size: 1rem;
    }
    
    /* Tarjetas de métricas */
    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 4px solid #00d4aa;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #1a3a2f;
    }
    
    .metric-label {
        font-size: 0.85rem;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #f8faf9;
    }
    
    [data-testid="stSidebar"] h2 {
        color: #1a3a2f;
    }
    
    /* Botones */
    .stButton > button {
        background: #00d4aa;
        color: #1a3a2f;
        border: none;
        padding: 0.75rem 2rem;
        font-weight: 600;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: #00b894;
        transform: translateY(-2px);
    }
    
    /* Expanders */
    .streamlit-expanderHeader {
        background: #f0f5f3;
        border-radius: 8px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #666;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        color: #1a3a2f;
        border-bottom-color: #00d4aa;
    }
    
    /* Disclaimer */
    .demo-badge {
        background: #fff3cd;
        color: #856404;
        padding: 0.5rem 1rem;
        border-radius: 6px;
        font-size: 0.85rem;
        text-align: center;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATOS SIMULADOS Y FUNCIONES DE CÁLCULO
# ============================================================

# Factores de riesgo por tipo de activo (simulados)
ASSET_RISK_FACTORS = {
    "Oficinas": {"base_risk": 0.12, "climate_sensitivity": 1.2},
    "Residencial": {"base_risk": 0.08, "climate_sensitivity": 1.0},
    "Retail": {"base_risk": 0.15, "climate_sensitivity": 1.3},
    "Logístico": {"base_risk": 0.10, "climate_sensitivity": 1.1},
    "Hotel": {"base_risk": 0.18, "climate_sensitivity": 1.4},
}

# Factores de ubicación (simulados)
LOCATION_FACTORS = {
    "Madrid": {"flood": 0.05, "heat": 0.25, "drought": 0.20},
    "Barcelona": {"flood": 0.15, "heat": 0.20, "drought": 0.15},
    "Valencia": {"flood": 0.25, "heat": 0.18, "drought": 0.12},
    "Sevilla": {"flood": 0.08, "heat": 0.35, "drought": 0.25},
    "Bilbao": {"flood": 0.20, "heat": 0.08, "drought": 0.05},
    "Lisboa": {"flood": 0.12, "heat": 0.22, "drought": 0.18},
    "París": {"flood": 0.18, "heat": 0.12, "drought": 0.08},
}

# Multiplicadores por escenario climático
SCENARIO_MULTIPLIERS = {
    "RCP 2.6 (Optimista)": 1.0,
    "RCP 4.5 (Moderado)": 1.5,
    "RCP 8.5 (Pesimista)": 2.2,
}

def calculate_coi(asset_value, asset_type, location, scenario, horizon_years):
    """
    Calcula el Cost of Inaction (simplificado para demo)
    En producción, aquí irían las ecuaciones reales de Longevity Partners
    """
    # Obtener factores
    asset_factors = ASSET_RISK_FACTORS[asset_type]
    location_factors = LOCATION_FACTORS[location]
    scenario_mult = SCENARIO_MULTIPLIERS[scenario]
    
    # Cálculo base de riesgo
    base_risk = asset_factors["base_risk"]
    climate_sens = asset_factors["climate_sensitivity"]
    
    # Riesgo climático combinado
    climate_risk = (
        location_factors["flood"] * 0.4 +
        location_factors["heat"] * 0.35 +
        location_factors["drought"] * 0.25
    ) * climate_sens * scenario_mult
    
    # Proyección temporal (incremento no lineal)
    yearly_results = []
    cumulative_coi = 0
    
    for year in range(1, horizon_years + 1):
        # Factor de crecimiento temporal
        time_factor = 1 + (year / horizon_years) * 0.5
        
        # COI anual
        annual_coi = asset_value * (base_risk + climate_risk) * time_factor * (year / horizon_years)
        cumulative_coi += annual_coi
        
        yearly_results.append({
            "Año": year,
            "COI Anual (€)": annual_coi,
            "COI Acumulado (€)": cumulative_coi,
            "Riesgo Inundación (€)": annual_coi * 0.4,
            "Riesgo Calor (€)": annual_coi * 0.35,
            "Riesgo Sequía (€)": annual_coi * 0.25,
        })
    
    return pd.DataFrame(yearly_results), cumulative_coi

def calculate_sensitivity(asset_value, asset_type, location, horizon_years):
    """Análisis de sensibilidad por escenario"""
    results = []
    for scenario, mult in SCENARIO_MULTIPLIERS.items():
        _, total_coi = calculate_coi(asset_value, asset_type, location, scenario, horizon_years)
        results.append({
            "Escenario": scenario,
            "COI Total (€)": total_coi,
            "% del Valor": (total_coi / asset_value) * 100
        })
    return pd.DataFrame(results)


# ============================================================
# INTERFAZ DE USUARIO
# ============================================================

# Badge de demo
st.markdown('<div class="demo-badge">🔬 DEMO DEMOSTRATIVA — Los cálculos son simulados para ilustrar la funcionalidad</div>', unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🌍 Cost of Inaction Calculator</h1>
    <p>Herramienta de análisis de riesgos climáticos para activos inmobiliarios</p>
</div>
""", unsafe_allow_html=True)

# Sidebar - Parámetros de entrada
with st.sidebar:
    st.markdown("## ⚙️ Parámetros del Activo")
    
    asset_value = st.number_input(
        "Valor del activo (€)",
        min_value=100000,
        max_value=1000000000,
        value=10000000,
        step=1000000,
        format="%d"
    )
    
    asset_type = st.selectbox(
        "Tipo de activo",
        options=list(ASSET_RISK_FACTORS.keys())
    )
    
    location = st.selectbox(
        "Ubicación",
        options=list(LOCATION_FACTORS.keys())
    )
    
    st.markdown("---")
    st.markdown("## 🌡️ Escenario Climático")
    
    scenario = st.radio(
        "Escenario RCP",
        options=list(SCENARIO_MULTIPLIERS.keys()),
        index=1
    )
    
    horizon = st.slider(
        "Horizonte temporal (años)",
        min_value=5,
        max_value=30,
        value=15
    )
    
    st.markdown("---")
    
    calculate_btn = st.button("🔄 Calcular COI", use_container_width=True)

# Cálculos
df_results, total_coi = calculate_coi(asset_value, asset_type, location, scenario, horizon)
df_sensitivity = calculate_sensitivity(asset_value, asset_type, location, horizon)

# Layout principal
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Cost of Inaction Total</div>
        <div class="metric-value">€{total_coi:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    pct_value = (total_coi / asset_value) * 100
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">% del Valor del Activo</div>
        <div class="metric-value">{pct_value:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    annual_avg = total_coi / horizon
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Impacto Anual Promedio</div>
        <div class="metric-value">€{annual_avg:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Tabs de visualización
tab1, tab2, tab3, tab4 = st.tabs(["📈 Proyección Temporal", "🎯 Análisis de Sensibilidad", "📊 Desglose de Riesgos", "📋 Datos"])

with tab1:
    # Gráfico de proyección temporal
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df_results["Año"],
        y=df_results["COI Acumulado (€)"],
        mode='lines+markers',
        name='COI Acumulado',
        line=dict(color='#00d4aa', width=3),
        marker=dict(size=8),
        fill='tozeroy',
        fillcolor='rgba(0, 212, 170, 0.1)'
    ))
    
    fig.add_trace(go.Bar(
        x=df_results["Año"],
        y=df_results["COI Anual (€)"],
        name='COI Anual',
        marker_color='#1a3a2f',
        opacity=0.7
    ))
    
    fig.update_layout(
        title=f"Proyección del Cost of Inaction a {horizon} años",
        xaxis_title="Año",
        yaxis_title="€",
        hovermode="x unified",
        template="plotly_white",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        height=450
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    # Comparación de escenarios
    fig_sens = go.Figure()
    
    colors = ['#00d4aa', '#2d5a47', '#1a3a2f']
    
    fig_sens.add_trace(go.Bar(
        x=df_sensitivity["Escenario"],
        y=df_sensitivity["COI Total (€)"],
        marker_color=colors,
        text=[f"€{v:,.0f}" for v in df_sensitivity["COI Total (€)"]],
        textposition='outside'
    ))
    
    fig_sens.update_layout(
        title="Comparación de Cost of Inaction por Escenario Climático",
        xaxis_title="Escenario",
        yaxis_title="COI Total (€)",
        template="plotly_white",
        height=400,
        showlegend=False
    )
    
    st.plotly_chart(fig_sens, use_container_width=True)
    
    # Tabla de sensibilidad
    st.markdown("##### Detalle por escenario")
    st.dataframe(
        df_sensitivity.style.format({
            "COI Total (€)": "€{:,.0f}",
            "% del Valor": "{:.1f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

with tab3:
    # Desglose por tipo de riesgo
    col1, col2 = st.columns(2)
    
    with col1:
        # Pie chart
        risk_breakdown = {
            "Inundación": df_results["Riesgo Inundación (€)"].sum(),
            "Olas de Calor": df_results["Riesgo Calor (€)"].sum(),
            "Sequía": df_results["Riesgo Sequía (€)"].sum(),
        }
        
        fig_pie = go.Figure(data=[go.Pie(
            labels=list(risk_breakdown.keys()),
            values=list(risk_breakdown.values()),
            hole=0.5,
            marker_colors=['#3498db', '#e74c3c', '#f39c12']
        )])
        
        fig_pie.update_layout(
            title="Distribución por Tipo de Riesgo",
            template="plotly_white",
            height=350
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Stacked area
        fig_stack = go.Figure()
        
        fig_stack.add_trace(go.Scatter(
            x=df_results["Año"], y=df_results["Riesgo Inundación (€)"],
            name="Inundación", stackgroup='one', fillcolor='rgba(52, 152, 219, 0.7)'
        ))
        fig_stack.add_trace(go.Scatter(
            x=df_results["Año"], y=df_results["Riesgo Calor (€)"],
            name="Olas de Calor", stackgroup='one', fillcolor='rgba(231, 76, 60, 0.7)'
        ))
        fig_stack.add_trace(go.Scatter(
            x=df_results["Año"], y=df_results["Riesgo Sequía (€)"],
            name="Sequía", stackgroup='one', fillcolor='rgba(243, 156, 18, 0.7)'
        ))
        
        fig_stack.update_layout(
            title="Evolución por Tipo de Riesgo",
            xaxis_title="Año",
            yaxis_title="€",
            template="plotly_white",
            height=350
        )
        
        st.plotly_chart(fig_stack, use_container_width=True)

with tab4:
    st.markdown("##### Datos completos de la proyección")
    
    # Formatear dataframe para mostrar
    df_display = df_results.copy()
    
    st.dataframe(
        df_display.style.format({
            "COI Anual (€)": "€{:,.0f}",
            "COI Acumulado (€)": "€{:,.0f}",
            "Riesgo Inundación (€)": "€{:,.0f}",
            "Riesgo Calor (€)": "€{:,.0f}",
            "Riesgo Sequía (€)": "€{:,.0f}",
        }),
        use_container_width=True,
        hide_index=True
    )

# Exportación
st.markdown("---")
st.markdown("### 📥 Exportar Resultados")

col1, col2, col3 = st.columns(3)

with col1:
    # Excel
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df_results.to_excel(writer, sheet_name='Proyección', index=False)
        df_sensitivity.to_excel(writer, sheet_name='Sensibilidad', index=False)
        
        # Resumen
        summary = pd.DataFrame({
            "Parámetro": ["Valor del Activo", "Tipo", "Ubicación", "Escenario", "Horizonte", "COI Total"],
            "Valor": [f"€{asset_value:,}", asset_type, location, scenario, f"{horizon} años", f"€{total_coi:,.0f}"]
        })
        summary.to_excel(writer, sheet_name='Resumen', index=False)
    
    st.download_button(
        label="📊 Descargar Excel",
        data=buffer.getvalue(),
        file_name=f"COI_Analysis_{location}_{datetime.now().strftime('%Y%m%d')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

with col2:
    # CSV
    csv = df_results.to_csv(index=False)
    st.download_button(
        label="📄 Descargar CSV",
        data=csv,
        file_name=f"COI_Data_{location}_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )

with col3:
    # Resumen como texto
    report = f"""
COST OF INACTION - INFORME RESUMEN
{'='*50}
Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}

PARÁMETROS DEL ANÁLISIS
-----------------------
Valor del activo: €{asset_value:,}
Tipo de activo: {asset_type}
Ubicación: {location}
Escenario climático: {scenario}
Horizonte temporal: {horizon} años

RESULTADOS PRINCIPALES
----------------------
Cost of Inaction Total: €{total_coi:,.0f}
Porcentaje del valor: {pct_value:.1f}%
Impacto anual promedio: €{annual_avg:,.0f}

DESGLOSE POR RIESGO
-------------------
Riesgo Inundación: €{df_results['Riesgo Inundación (€)'].sum():,.0f}
Riesgo Olas de Calor: €{df_results['Riesgo Calor (€)'].sum():,.0f}
Riesgo Sequía: €{df_results['Riesgo Sequía (€)'].sum():,.0f}

{'='*50}
Generado por: Cost of Inaction Calculator (Demo)
    """
    
    st.download_button(
        label="📝 Descargar Resumen",
        data=report,
        file_name=f"COI_Summary_{location}_{datetime.now().strftime('%Y%m%d')}.txt",
        mime="text/plain"
    )

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.85rem; padding: 2rem 0;">
    <strong>Demo desarrollada por Javier González Castillo</strong><br>
    Propuesta técnica para Longevity Partners | Referencia: COI_TD26<br><br>
    <em>Esta es una demostración funcional. Los cálculos utilizan fórmulas simplificadas para ilustrar las capacidades de la herramienta.
    La versión de producción implementaría la metodología completa de Longevity Partners.</em>
</div>
""", unsafe_allow_html=True)
