import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Configuración de la página
st.set_page_config(
    page_title="Transformaciones Geométricas - Bresenham",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .section-header {
        color: #ff7f0e;
        border-bottom: 3px solid #ff7f0e;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
    .info-box {
        background-color: #e3f2fd;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #2196f3;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #e8f5e9;
        padding: 1rem;
        border-radius: 8px;
        border-left: 5px solid #4caf50;
        margin: 1rem 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 1.2rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown('<h1 class="main-header">🔄 Transformaciones Geométricas en Bresenham</h1>', unsafe_allow_html=True)
st.markdown("### *Inversión (Reflexión) y Traslación*")
st.markdown("---")

# Sidebar con navegación y controles
with st.sidebar:
    st.image("https://via.placeholder.com/300x100/1f77b4/ffffff?text=Transformaciones", use_container_width=True)
    st.markdown("## 📚 Navegación")
    
    seccion = st.radio(
        "Selecciona una sección:",
        ["🏠 Introducción", "🔄 Reflexión", "➡️ Traslación", "🎯 Ejemplo Completo", "📊 Playground Interactivo"]
    )
    
    st.markdown("---")
    st.markdown("### ⚙️ Configuración de Ejemplo")
    x1 = st.number_input("x₁ (punto A)", value=8, step=1)
    y1 = st.number_input("y₁ (punto A)", value=2, step=1)
    x2 = st.number_input("x₂ (punto B)", value=2, step=1)
    y2 = st.number_input("y₂ (punto B)", value=5, step=1)
    
    st.markdown("---")
    st.markdown("**👤 Presentado por:** Evel Lopez Quiroz")
    st.markdown("**📅 Fecha:** 21 de octubre de 2025")

# --- SECCIÓN: INTRODUCCIÓN ---
if seccion == "🏠 Introducción":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<h2 class="section-header">¿Qué son las Transformaciones Geométricas?</h2>', unsafe_allow_html=True)
        st.markdown("""
        <div class="info-box">
        Las transformaciones geométricas son operaciones que modifican la posición, 
        orientación o escala de figuras en el plano, manteniendo sus propiedades fundamentales.
        
        En el contexto del **Algoritmo de Bresenham**, estas transformaciones nos permiten:
        - ✅ Normalizar cualquier línea a un caso estándar (0 ≤ m ≤ 1)
        - ✅ Simplificar los cálculos computacionales
        - ✅ Manejar todos los cuadrantes y pendientes posibles
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🎯 Tipos de Transformaciones")
        
        tab1, tab2 = st.tabs(["**Reflexión (Inversión)**", "**Traslación**"])
        
        with tab1:
            st.markdown("""
            **Reflexión:** Crea una imagen espejada de una figura respecto a un eje.
            - 🔹 Preserva distancias y ángulos (isometría)
            - 🔹 Invierte la orientación
            - 🔹 Se representa mediante matrices de transformación
            """)
        
        with tab2:
            st.markdown("""
            **Traslación:** Desplaza una figura sin cambiar forma, tamaño ni orientación.
            - 🔹 Mueve todos los puntos la misma distancia
            - 🔹 Facilita cálculos al mover al origen
            - 🔹 Es completamente reversible
            """)
    
    with col2:
        st.markdown("### 📐 Conceptos Clave")
        st.info("**Isometría**: Transformación que preserva distancias")
        st.warning("**Pendiente (m)**: Δy / Δx")
        st.success("**Objetivo**: Normalizar a 0 ≤ m ≤ 1")

# --- SECCIÓN: REFLEXIÓN ---
elif seccion == "🔄 Reflexión":
    st.markdown('<h2 class="section-header">🔄 Reflexión (Inversión)</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <h3>📘 Definición</h3>
    Una reflexión es una transformación geométrica que crea una imagen espejada de una 
    figura en relación a una línea recta (eje de reflexión). Matemáticamente se expresa como:
    
    <p style="text-align: center; font-size: 1.3rem; margin: 1rem 0;">
    <b>P' = R × P</b>
    </p>
    
    Donde <b>R</b> es la matriz de reflexión y <b>P</b> es el punto original.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📊 Tipos de Reflexión")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### **Reflexión en eje X**")
        st.markdown("**(x, y) → (x, −y)**")
        st.latex(r"\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}")
        st.caption("Invierte verticalmente")
    
    with col2:
        st.markdown("#### **Reflexión en eje Y**")
        st.markdown("**(x, y) → (−x, y)**")
        st.latex(r"\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}")
        st.caption("Invierte horizontalmente")
    
    with col3:
        st.markdown("#### **Intercambio de ejes**")
        st.markdown("**(x, y) → (y, x)**")
        st.latex(r"\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}")
        st.caption("Reflexión sobre y = x")
    
    st.markdown("---")
    
    # Criterios de aplicación
    st.markdown("### 🎯 Criterios de Aplicación en Bresenham")
    
    criterios_df = pd.DataFrame({
        "Condición": ["Δx < 0", "Δy < 0", "|Δy| > |Δx|"],
        "Problema": ["Línea hacia izquierda", "Línea descendente", "Pendiente > 1"],
        "Solución": ["Reflexión en eje Y", "Reflexión en eje X", "Intercambio de ejes"],
        "Resultado": ["Δx > 0", "Δy > 0", "|Δy| ≤ |Δx|"]
    })
    
    st.dataframe(criterios_df, use_container_width=True, hide_index=True)
    
    # Ejemplo visual
    st.markdown("### 📈 Visualización Interactiva")
    
    dx = x2 - x1
    dy = y2 - y1
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Δx", dx)
        st.metric("Δy", dy)
        st.metric("Pendiente (m)", f"{dy/dx:.2f}" if dx != 0 else "∞")
    
    with col2:
        necesita_ref_y = dx < 0
        necesita_ref_x = dy < 0
        necesita_swap = abs(dy) > abs(dx)
        
        st.markdown("**Transformaciones necesarias:**")
        st.checkbox("Reflexión en Y (Δx < 0)", value=necesita_ref_y, disabled=True)
        st.checkbox("Reflexión en X (Δy < 0)", value=necesita_ref_x, disabled=True)
        st.checkbox("Intercambio de ejes (|Δy| > |Δx|)", value=necesita_swap, disabled=True)
    
    # Gráfica de reflexión
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Original
    ax1.plot([x1, x2], [y1, y2], 'ro-', linewidth=2, markersize=10, label='Línea Original')
    ax1.scatter([x1, x2], [y1, y2], s=200, c='red', zorder=5)
    ax1.text(x1, y1-0.5, f'A({x1},{y1})', ha='center', fontsize=12, fontweight='bold')
    ax1.text(x2, y2+0.5, f'B({x2},{y2})', ha='center', fontsize=12, fontweight='bold')
    ax1.axhline(0, color='black', linewidth=0.5)
    ax1.axvline(0, color='black', linewidth=0.5)
    ax1.grid(True, alpha=0.3)
    ax1.set_xlabel('X', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Y', fontsize=12, fontweight='bold')
    ax1.set_title('Línea Original', fontsize=14, fontweight='bold')
    ax1.legend(fontsize=11)
    
    # Reflejada
    if necesita_ref_y:
        x1_ref, x2_ref = -x1, -x2
        y1_ref, y2_ref = y1, y2
        tipo_ref = "Reflexión en eje Y"
    else:
        x1_ref, x2_ref = x1, x2
        y1_ref, y2_ref = y1, y2
        tipo_ref = "Sin reflexión necesaria"
    
    ax2.plot([x1_ref, x2_ref], [y1_ref, y2_ref], 'bo-', linewidth=2, markersize=10, label='Línea Reflejada')
    ax2.scatter([x1_ref, x2_ref], [y1_ref, y2_ref], s=200, c='blue', zorder=5)
    ax2.text(x1_ref, y1_ref-0.5, f"A'({x1_ref},{y1_ref})", ha='center', fontsize=12, fontweight='bold')
    ax2.text(x2_ref, y2_ref+0.5, f"B'({x2_ref},{y2_ref})", ha='center', fontsize=12, fontweight='bold')
    ax2.axhline(0, color='black', linewidth=0.5)
    ax2.axvline(0, color='black', linewidth=0.5)
    ax2.grid(True, alpha=0.3)
    ax2.set_xlabel('X', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Y', fontsize=12, fontweight='bold')
    ax2.set_title(tipo_ref, fontsize=14, fontweight='bold')
    ax2.legend(fontsize=11)
    
    plt.tight_layout()
    st.pyplot(fig)
    
    st.markdown("""
    <div class="success-box">
    ✅ <b>Conclusión:</b> La reflexión permite que Bresenham maneje cualquier dirección y pendiente 
    normalizando la línea a un caso estándar donde 0 ≤ m ≤ 1 y Δx > 0.
    </div>
    """, unsafe_allow_html=True)

# --- SECCIÓN: TRASLACIÓN ---
elif seccion == "➡️ Traslación":
    st.markdown('<h2 class="section-header">➡️ Traslación</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <h3>📘 Definición</h3>
    La traslación es una transformación que desplaza todos los puntos de una figura 
    la misma distancia en una dirección específica, sin alterar su forma, tamaño ni orientación.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🔢 Fórmula de Traslación")
        st.latex(r"P' = P + T")
        st.latex(r"(x', y') = (x - x_1, y - y_1)")
        st.markdown("*Mueve el punto inicial A al origen (0,0)*")
    
    with col2:
        st.markdown("### 🔄 Fórmula de Retraslación")
        st.latex(r"P = P' + T^{-1}")
        st.latex(r"(x, y) = (x' + x_1, y' + y_1)")
        st.markdown("*Devuelve los puntos a su posición original*")
    
    st.markdown("---")
    
    # Ventajas
    st.markdown("### ✨ Ventajas en Bresenham")
    
    ventajas_col1, ventajas_col2, ventajas_col3 = st.columns(3)
    
    with ventajas_col1:
        st.info("**🎯 Simplicidad**\n\nIniciar desde (0,0) simplifica las ecuaciones")
    
    with ventajas_col2:
        st.info("**⚡ Eficiencia**\n\nReduce operaciones aritméticas")
    
    with ventajas_col3:
        st.info("**🔄 Reversible**\n\nFácil retornar a coordenadas originales")
    
    # Ejemplo paso a paso
    st.markdown("### 📊 Ejemplo Paso a Paso")
    
    st.markdown(f"**Línea Original:** A({x1},{y1}) → B({x2},{y2})")
    
    # Traslación
    x1_t, y1_t = 0, 0
    x2_t, y2_t = x2 - x1, y2 - y1
    
    st.markdown(f"**Después de Traslación:** A'({x1_t},{y1_t}) → B'({x2_t},{y2_t})")
    
    dx_t = abs(x2_t - x1_t)
    dy_t = abs(y2_t - y1_t)
    
    st.markdown(f"**Nuevos deltas:** Δx' = {dx_t}, Δy' = {dy_t}")
    
    # Algoritmo de Bresenham simplificado
    if dx_t > 0:
        p0 = 2 * dy_t - dx_t
        
        st.markdown(f"**Parámetro inicial:** p₀ = 2Δy' − Δx' = 2({dy_t}) − {dx_t} = {p0}")
        
        # Tabla de iteraciones
        st.markdown("#### 📋 Tabla de Iteraciones (Coordenadas Trasladadas)")
        
        x_vals, y_vals, p_vals, decisiones = [0], [0], [p0], []
        x, y, p = 0, 0, p0
        
        for k in range(dx_t):
            if p < 0:
                decisiones.append("E")
                x += 1
                p += 2 * dy_t
            else:
                decisiones.append("NE")
                x += 1
                y += 1
                p += 2 * dy_t - 2 * dx_t
            
            x_vals.append(x)
            y_vals.append(y)
            p_vals.append(p)
        
        tabla_bresenham = pd.DataFrame({
            "k": list(range(len(x_vals))),
            "x'": x_vals,
            "y'": y_vals,
            "pₖ": [p0] + p_vals[:-1],
            "Decisión": ["-"] + decisiones
        })
        
        st.dataframe(tabla_bresenham, use_container_width=True, hide_index=True)
        
        # Retraslación
        st.markdown("#### 🔄 Tabla de Retraslación")
        
        x_orig = [x + x1 for x in x_vals]
        y_orig = [y + y1 for y in y_vals]
        
        tabla_retras = pd.DataFrame({
            "x'": x_vals,
            "y'": y_vals,
            "x": x_orig,
            "y": y_orig
        })
        
        st.dataframe(tabla_retras, use_container_width=True, hide_index=True)
    
    # Visualización
    st.markdown("### 📈 Visualización Comparativa")
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    # Línea original
    axes[0].plot([x1, x2], [y1, y2], 'ro-', linewidth=2, markersize=10)
    axes[0].scatter([x1, x2], [y1, y2], s=200, c='red', zorder=5)
    axes[0].text(x1, y1-0.5, f'A({x1},{y1})', ha='center', fontsize=11, fontweight='bold')
    axes[0].text(x2, y2+0.5, f'B({x2},{y2})', ha='center', fontsize=11, fontweight='bold')
    axes[0].axhline(0, color='black', linewidth=0.5)
    axes[0].axvline(0, color='black', linewidth=0.5)
    axes[0].grid(True, alpha=0.3)
    axes[0].set_title('1. Línea Original', fontsize=13, fontweight='bold')
    axes[0].set_xlabel('X', fontsize=11)
    axes[0].set_ylabel('Y', fontsize=11)
    
    # Línea trasladada
    axes[1].plot([x1_t, x2_t], [y1_t, y2_t], 'go-', linewidth=2, markersize=10)
    axes[1].scatter([x1_t, x2_t], [y1_t, y2_t], s=200, c='green', zorder=5)
    axes[1].text(x1_t+0.3, y1_t+0.3, f"A'({x1_t},{y1_t})", ha='left', fontsize=11, fontweight='bold')
    axes[1].text(x2_t, y2_t+0.5, f"B'({x2_t},{y2_t})", ha='center', fontsize=11, fontweight='bold')
    axes[1].axhline(0, color='black', linewidth=0.5)
    axes[1].axvline(0, color='black', linewidth=0.5)
    axes[1].grid(True, alpha=0.3)
    axes[1].set_title('2. Traslación al Origen', fontsize=13, fontweight='bold')
    axes[1].set_xlabel('X', fontsize=11)
    axes[1].set_ylabel('Y', fontsize=11)
    
    # Puntos de Bresenham retrasladados
    if dx_t > 0:
        axes[2].plot(x_orig, y_orig, 'b.-', linewidth=1.5, markersize=8)
        axes[2].scatter(x_orig, y_orig, s=100, c='blue', zorder=5, alpha=0.7)
        axes[2].plot([x1, x2], [y1, y2], 'r--', alpha=0.3, linewidth=2, label='Línea ideal')
    axes[2].axhline(0, color='black', linewidth=0.5)
    axes[2].axvline(0, color='black', linewidth=0.5)
    axes[2].grid(True, alpha=0.3)
    axes[2].set_title('3. Resultado Final (Retrasladado)', fontsize=13, fontweight='bold')
    axes[2].set_xlabel('X', fontsize=11)
    axes[2].set_ylabel('Y', fontsize=11)
    axes[2].legend()
    
    plt.tight_layout()
    st.pyplot(fig)
    
    st.markdown("""
    <div class="success-box">
    ✅ <b>Conclusión:</b> La traslación simplifica dramáticamente los cálculos de Bresenham 
    al comenzar desde el origen, manteniendo la forma exacta de la línea.
    </div>
    """, unsafe_allow_html=True)

# --- SECCIÓN: EJEMPLO COMPLETO ---
elif seccion == "🎯 Ejemplo Completo":
    st.markdown('<h2 class="section-header">🎯 Proceso Completo: Reflexión + Traslación</h2>', unsafe_allow_html=True)
    
    st.markdown(f"""
    ### 📍 Datos de Entrada
    **Línea:** A({x1},{y1}) → B({x2},{y2})
    """)
    
    dx = x2 - x1
    dy = y2 - y1
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Δx", dx)
    with col2:
        st.metric("Δy", dy)
    with col3:
        st.metric("Pendiente", f"{dy/dx:.3f}" if dx != 0 else "∞")
    
    st.markdown("---")
    
    # Paso 1: Análisis
    st.markdown("### 🔍 Paso 1: Análisis de Dirección")
    
    necesita_ref_y = dx < 0
    necesita_ref_x = dy < 0
    necesita_swap = abs(dy) > abs(dx)
    
    analisis = []
    if necesita_ref_y:
        analisis.append("✓ Δx < 0 → Aplicar reflexión en eje Y")
    if necesita_ref_x:
        analisis.append("✓ Δy < 0 → Aplicar reflexión en eje X")
    if necesita_swap:
        analisis.append("✓ |Δy| > |Δx| → Intercambiar ejes")
    
    if not analisis:
        analisis.append("✓ La línea ya está en el primer octante (0 ≤ m ≤ 1)")
    
    for item in analisis:
        st.info(item)
    
    # Paso 2: Aplicar transformaciones
    st.markdown("### 🔄 Paso 2: Aplicar Transformaciones")
    
    x1_trans, y1_trans = x1, y1
    x2_trans, y2_trans = x2, y2
    transformaciones = []
    
    if necesita_ref_y:
        x1_trans, x2_trans = -x1_trans, -x2_trans
        transformaciones.append(f"Reflexión Y: A({x1_trans},{y1_trans}), B({x2_trans},{y2_trans})")
    
    if necesita_ref_x:
        y1_trans, y2_trans = -y1_trans, -y2_trans
        transformaciones.append(f"Reflexión X: A({x1_trans},{y1_trans}), B({x2_trans},{y2_trans})")
    
    if necesita_swap:
        x1_trans, y1_trans = y1_trans, x1_trans
        x2_trans, y2_trans = y2_trans, x2_trans
        transformaciones.append(f"Intercambio: A({x1_trans},{y1_trans}), B({x2_trans},{y2_trans})")
    
    for t in transformaciones:
        st.success(t)
    
    # Paso 3: Traslación
    st.markdown("### ➡️ Paso 3: Traslación al Origen")
    
    x1_final = 0
    y1_final = 0
    x2_final = x2_trans - x1_trans
    y2_final = y2_trans - y1_trans
    
    st.write(f"**Punto trasladado:** A'({x1_final},{y1_final}), B'({x2_final},{y2_final})")
    st.write(f"**Deltas finales:** Δx' = {abs(x2_final)}, Δy' = {abs(y2_final)}")
    
    # Paso 4: Bresenham
    st.markdown("### 🖥️ Paso 4: Algoritmo de Bresenham")
    
    if abs(x2_final) > 0:
        dx_final = abs(x2_final)
        dy_final = abs(y2_final)
        p0 = 2 * dy_final - dx_final
        
        st.code(f"p₀ = 2 × {dy_final} - {dx_final} = {p0}", language="python")
        
        # Ejecutar Bresenham
        puntos = [(0, 0)]
        x, y, p = 0, 0, p0
        
        for _ in range(dx_final):
            if p < 0:
                x += 1
                p += 2 * dy_final
            else:
                x += 1
                y += 1
                p += 2 * dy_final - 2 * dx_final
            puntos.append((x, y))
        
        st.write(f"**Puntos generados:** {len(puntos)} pixeles")
        
        # Visualización final
        fig = plt.figure(figsize=(16, 6))
        gs = fig.add_gridspec(1, 3, hspace=0.3, wspace=0.3)
        
        ax1 = fig.add_subplot(gs[0, 0])
        ax2 = fig.add_subplot(gs[0, 1])
        ax3 = fig.add_subplot(gs[0, 2])
        
        # Original
        ax1.plot([x1, x2], [y1, y2], 'ro-', linewidth=3, markersize=12, label='Original')
        ax1.scatter([x1, x2], [y1, y2], s=250, c='red', zorder=5, edgecolor='darkred', linewidth=2)
        ax1.grid(True, alpha=0.4)
        ax1.set_title('Original', fontsize=14, fontweight='bold')
        ax1.legend(fontsize=11)
        
        # Trasladada
        ax2.plot([0, x2_final], [0, y2_final], 'go-', linewidth=3, markersize=12, label='Trasladada')
        ax2.scatter([0, x2_final], [0, y2_final], s=250, c='green', zorder=5, edgecolor='darkgreen', linewidth=2)
        ax2.axhline(0, color='black', linewidth=1)
        ax2.axvline(0, color='black', linewidth=1)
        ax2.grid(True, alpha=0.4)
        ax2.set_title('Trasladada al Origen', fontsize=14, fontweight='bold')
        ax2.legend(fontsize=11)
        
        # Bresenham
        px, py = zip(*puntos)
        ax3.plot(px, py, 'b.-', linewidth=2, markersize=10, label='Bresenham')
        ax3.plot([0, x2_final], [0, y2_final], 'r--', alpha=0.3, linewidth=2, label='Ideal')
        ax3.scatter(px, py, s=150, c='blue', zorder=5, alpha=0.7, edgecolor='darkblue', linewidth=1.5)
        ax3.grid(True, alpha=0.4)
        ax3.set_title('Algoritmo Aplicado', fontsize=14, fontweight='bold')
        ax3.legend(fontsize=11)
        
        st.pyplot(fig)
    
    st.markdown("""
    <div class="success-box">
    ✅ <b>Proceso Completado:</b> Se aplicaron las transformaciones necesarias para normalizar 
    la línea y ejecutar el algoritmo de Bresenham eficientemente.
    </div>
    """, unsafe_allow_html=True)

# --- SECCIÓN: PLAYGROUND ---
else:  # Playground Interactivo
    st.markdown('<h2 class="section-header">📊 Playground Interactivo</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    🎮 <b>Experimenta en tiempo real</b> con diferentes líneas y observa cómo se aplican 
    las transformaciones automáticamente.
    </div>
    """, unsafe_allow_html=True)
    
    # Controles interactivos
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Punto A (Inicio)")
        px1 = st.slider("X₁", -10, 10, x1, key="px1")
        py1 = st.slider("Y₁", -10, 10, y1, key="py1")
    
    with col2:
        st.markdown("### 🎯 Punto B (Final)")
        px2 = st.slider("X₂", -10, 10, x2, key="px2")
        py2 = st.slider("Y₂", -10, 10, y2, key="py2")
    
    # Botones de ejemplo
    st.markdown("### 📌 Ejemplos Rápidos")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🔵 Octante 1", use_container_width=True):
            px1, py1, px2, py2 = 0, 0, 5, 2
    with col2:
        if st.button("🟢 Octante 2", use_container_width=True):
            px1, py1, px2, py2 = 0, 0, 2, 5
    with col3:
        if st.button("🟡 Negativa", use_container_width=True):
            px1, py1, px2, py2 = 8, 2, 2, 5
    with col4:
        if st.button("🔴 Descendente", use_container_width=True):
            px1, py1, px2, py2 = 0, 5, 5, 0
    
    st.markdown("---")
    
    # Cálculos
    pdx = px2 - px1
    pdy = py2 - py1
    
    # Métricas
    st.markdown("### 📊 Análisis Automático")
    
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    
    with metric_col1:
        st.metric("Δx", pdx, delta=None)
    with metric_col2:
        st.metric("Δy", pdy, delta=None)
    with metric_col3:
        pendiente = pdy/pdx if pdx != 0 else float('inf')
        st.metric("Pendiente", f"{pendiente:.2f}" if pendiente != float('inf') else "∞")
    with metric_col4:
        distancia = np.sqrt(pdx**2 + pdy**2)
        st.metric("Distancia", f"{distancia:.2f}")
    
    # Determinar transformaciones necesarias
    st.markdown("### 🔧 Transformaciones Requeridas")
    
    trans_col1, trans_col2, trans_col3 = st.columns(3)
    
    ref_y_needed = pdx < 0
    ref_x_needed = pdy < 0
    swap_needed = abs(pdy) > abs(pdx)
    
    with trans_col1:
        if ref_y_needed:
            st.error("❌ Δx < 0")
            st.warning("➡️ Reflexión en Y")
        else:
            st.success("✅ Δx ≥ 0")
    
    with trans_col2:
        if ref_x_needed:
            st.error("❌ Δy < 0")
            st.warning("➡️ Reflexión en X")
        else:
            st.success("✅ Δy ≥ 0")
    
    with trans_col3:
        if swap_needed:
            st.error("❌ |Δy| > |Δx|")
            st.warning("➡️ Intercambio")
        else:
            st.success("✅ |Δy| ≤ |Δx|")
    
    # Proceso de transformación paso a paso
    st.markdown("### 🔄 Proceso de Transformación")
    
    # Estado inicial
    x1_t, y1_t = px1, py1
    x2_t, y2_t = px2, py2
    pasos = [f"**Inicio:** A({x1_t},{y1_t}) → B({x2_t},{y2_t})"]
    
    # Aplicar reflexiones
    if ref_y_needed:
        x1_t, x2_t = -x1_t, -x2_t
        pasos.append(f"**Reflexión Y:** A({x1_t},{y1_t}) → B({x2_t},{y2_t})")
    
    if ref_x_needed:
        y1_t, y2_t = -y1_t, -y2_t
        pasos.append(f"**Reflexión X:** A({x1_t},{y1_t}) → B({x2_t},{y2_t})")
    
    if swap_needed:
        x1_t, y1_t = y1_t, x1_t
        x2_t, y2_t = y2_t, x2_t
        pasos.append(f"**Intercambio:** A({x1_t},{y1_t}) → B({x2_t},{y2_t})")
    
    # Traslación
    x2_final = x2_t - x1_t
    y2_final = y2_t - y1_t
    pasos.append(f"**Traslación:** A(0,0) → B({x2_final},{y2_final})")
    
    for i, paso in enumerate(pasos, 1):
        st.markdown(f"{i}. {paso}")
    
    st.markdown("---")
    
    # Visualización completa
    st.markdown("### 📈 Visualización Completa del Proceso")
    
    # Crear figura con subplots
    fig = plt.figure(figsize=(20, 12))
    gs = fig.add_gridspec(2, 3, hspace=0.3, wspace=0.3)
    
    # 1. Línea Original
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.plot([px1, px2], [py1, py2], 'ro-', linewidth=3, markersize=12)
    ax1.scatter([px1, px2], [py1, py2], s=300, c='red', zorder=5, edgecolor='darkred', linewidth=2)
    ax1.text(px1, py1-0.7, f'A({px1},{py1})', ha='center', fontsize=12, fontweight='bold', 
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    ax1.text(px2, py2+0.7, f'B({px2},{py2})', ha='center', fontsize=12, fontweight='bold',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    ax1.axhline(0, color='black', linewidth=1)
    ax1.axvline(0, color='black', linewidth=1)
    ax1.grid(True, alpha=0.4, linestyle='--')
    ax1.set_title('1 Línea Original', fontsize=15, fontweight='bold', pad=15)
    ax1.set_xlabel('X', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Y', fontsize=12, fontweight='bold')
    
    # 2. Después de Reflexiones
    ax2 = fig.add_subplot(gs[0, 1])
    x1_ref, y1_ref = px1, py1
    x2_ref, y2_ref = px2, py2
    if ref_y_needed:
        x1_ref, x2_ref = -x1_ref, -x2_ref
    if ref_x_needed:
        y1_ref, y2_ref = -y1_ref, -y2_ref
    if swap_needed:
        x1_ref, y1_ref = y1_ref, x1_ref
        x2_ref, y2_ref = y2_ref, x2_ref
    
    ax2.plot([px1, px2], [py1, py2], 'r--', linewidth=2, alpha=0.3, label='Original')
    ax2.plot([x1_ref, x2_ref], [y1_ref, y2_ref], 'bo-', linewidth=3, markersize=12, label='Reflejada')
    ax2.scatter([x1_ref, x2_ref], [y1_ref, y2_ref], s=300, c='blue', zorder=5, edgecolor='darkblue', linewidth=2)
    ax2.axhline(0, color='black', linewidth=1)
    ax2.axvline(0, color='black', linewidth=1)
    ax2.grid(True, alpha=0.4, linestyle='--')
    ax2.set_title('2 Después de Reflexiones', fontsize=15, fontweight='bold', pad=15)
    ax2.set_xlabel('X', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Y', fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    
    # 3. Después de Traslación
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.plot([x1_ref, x2_ref], [y1_ref, y2_ref], 'b--', linewidth=2, alpha=0.3, label='Reflejada')
    ax3.plot([0, x2_final], [0, y2_final], 'go-', linewidth=3, markersize=12, label='Trasladada')
    ax3.scatter([0, x2_final], [0, y2_final], s=300, c='green', zorder=5, edgecolor='darkgreen', linewidth=2)
    ax3.text(0.3, 0.3, 'A\'(0,0)', ha='left', fontsize=11, fontweight='bold',
             bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))
    ax3.text(x2_final, y2_final+0.5, f"B'({x2_final},{y2_final})", ha='center', fontsize=11, fontweight='bold',
             bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))
    ax3.axhline(0, color='black', linewidth=1)
    ax3.axvline(0, color='black', linewidth=1)
    ax3.grid(True, alpha=0.4, linestyle='--')
    ax3.set_title('3 Trasladada al Origen', fontsize=15, fontweight='bold', pad=15)
    ax3.set_xlabel('X', fontsize=12, fontweight='bold')
    ax3.set_ylabel('Y', fontsize=12, fontweight='bold')
    ax3.legend(fontsize=10)
    
    # 4. Bresenham (coordenadas trasladadas)
    if abs(x2_final) > 0:
        dx_final = abs(x2_final)
        dy_final = abs(y2_final)
        
        # Ejecutar Bresenham
        puntos_bresenham = [(0, 0)]
        x, y = 0, 0
        p = 2 * dy_final - dx_final
        
        for _ in range(dx_final):
            if p < 0:
                x += 1
                p += 2 * dy_final
            else:
                x += 1
                y += 1
                p += 2 * dy_final - 2 * dx_final
            puntos_bresenham.append((x, y))
        
        ax4 = fig.add_subplot(gs[1, 0])
        pbx, pby = zip(*puntos_bresenham)
        ax4.plot([0, x2_final], [0, y2_final], 'g--', linewidth=2, alpha=0.3, label='Línea ideal')
        ax4.plot(pbx, pby, 'purple', linewidth=2, marker='s', markersize=8, label='Bresenham')
        ax4.scatter(pbx, pby, s=200, c='purple', zorder=5, alpha=0.7, edgecolor='indigo', linewidth=2)
        ax4.axhline(0, color='black', linewidth=1)
        ax4.axvline(0, color='black', linewidth=1)
        ax4.grid(True, alpha=0.4, linestyle='--')
        ax4.set_title('4 Algoritmo de Bresenham', fontsize=15, fontweight='bold', pad=15)
        ax4.set_xlabel('X', fontsize=12, fontweight='bold')
        ax4.set_ylabel('Y', fontsize=12, fontweight='bold')
        ax4.legend(fontsize=10)
        
        # 5. Tabla de iteraciones
        ax5 = fig.add_subplot(gs[1, 1])
        ax5.axis('off')
        
        # Crear tabla de datos
        tabla_data = []
        x, y = 0, 0
        p = 2 * dy_final - dx_final
        tabla_data.append([0, 0, 0, p, "inicio"])
        
        for k in range(1, min(dx_final + 1, 10)):  # Limitar a 10 filas
            if p < 0:
                x += 1
                p_prev = p
                p += 2 * dy_final
                tabla_data.append([k, x, y, p_prev, "E →"])
            else:
                x += 1
                y += 1
                p_prev = p
                p += 2 * dy_final - 2 * dx_final
                tabla_data.append([k, x, y, p_prev, "NE ↗"])
        
        tabla_text = "k   x'  y'   pₖ   Dec.\n" + "-" * 30 + "\n"
        for row in tabla_data:
            tabla_text += f"{row[0]:<4}{row[1]:<4}{row[2]:<5}{row[3]:<5} {row[4]}\n"
        
        ax5.text(0.1, 0.9, tabla_text, fontsize=11, family='monospace', 
                verticalalignment='top', fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))
        ax5.set_title('5 Tabla de Iteraciones', fontsize=15, fontweight='bold', pad=15)
        
        # 6. Resultado final retrasladado
        ax6 = fig.add_subplot(gs[1, 2])
        
        # Retrasladar puntos
        puntos_finales = []
        for pt in puntos_bresenham:
            x_orig, y_orig = pt[0], pt[1]
            
            # Revertir traslación
            x_orig += x1_ref
            y_orig += y1_ref
            
            # Revertir swap
            if swap_needed:
                x_orig, y_orig = y_orig, x_orig
            
            # Revertir reflexiones
            if ref_x_needed:
                y_orig = -y_orig
            if ref_y_needed:
                x_orig = -x_orig
            
            puntos_finales.append((x_orig, y_orig))
        
        pfx, pfy = zip(*puntos_finales)
        ax6.plot([px1, px2], [py1, py2], 'r--', linewidth=2, alpha=0.4, label='Original ideal')
        ax6.plot(pfx, pfy, 'purple', linewidth=2, marker='s', markersize=8, label='Bresenham final')
        ax6.scatter(pfx, pfy, s=200, c='purple', zorder=5, alpha=0.7, edgecolor='indigo', linewidth=2)
        ax6.scatter([px1, px2], [py1, py2], s=300, c='red', marker='X', zorder=6, edgecolor='darkred', linewidth=2)
        ax6.axhline(0, color='black', linewidth=1)
        ax6.axvline(0, color='black', linewidth=1)
        ax6.grid(True, alpha=0.4, linestyle='--')
        ax6.set_title('6️⃣ Resultado Final (Retrasladado)', fontsize=15, fontweight='bold', pad=15)
        ax6.set_xlabel('X', fontsize=12, fontweight='bold')
        ax6.set_ylabel('Y', fontsize=12, fontweight='bold')
        ax6.legend(fontsize=10)
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Resumen final
    st.markdown("---")
    st.markdown("### 📋 Resumen del Proceso")
    
    resumen_col1, resumen_col2 = st.columns(2)
    
    with resumen_col1:
        st.markdown("#### ✨ Transformaciones Aplicadas")
        transformaciones_aplicadas = []
        if ref_y_needed:
            transformaciones_aplicadas.append("🔄 Reflexión en eje Y")
        if ref_x_needed:
            transformaciones_aplicadas.append("🔄 Reflexión en eje X")
        if swap_needed:
            transformaciones_aplicadas.append("🔄 Intercambio de ejes")
        transformaciones_aplicadas.append("➡️ Traslación al origen")
        transformaciones_aplicadas.append("🖥️ Algoritmo de Bresenham")
        transformaciones_aplicadas.append("↩️ Retraslación inversa")
        
        for t in transformaciones_aplicadas:
            st.markdown(f"- {t}")
    
    with resumen_col2:
        st.markdown("#### 📊 Estadísticas")
        if abs(x2_final) > 0:
            st.markdown(f"- **Puntos generados:** {len(puntos_bresenham)}")
            st.markdown(f"- **Deltas finales:** Δx'={dx_final}, Δy'={dy_final}")
            st.markdown(f"- **Parámetro inicial:** p₀={2 * dy_final - dx_final}")
            st.markdown(f"- **Pendiente final:** {dy_final/dx_final:.3f}")
    
    st.markdown("""
    <div class="success-box">
    🎉 <b>¡Experimenta con diferentes puntos!</b> Observa cómo las transformaciones se adaptan 
    automáticamente para normalizar cualquier línea al primer octante.
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem 0; color: #666;">
    <p style="font-size: 1.1rem;"><b>Transformaciones Geométricas en el Algoritmo de Bresenham</b></p>
    <p>Presentado por: <b>Evel Lopez Quiroz</b> | Fecha: <b>21 de octubre de 2025</b></p>
    <p style="font-size: 0.9rem; margin-top: 1rem;">
        💡 <i>Las transformaciones geométricas son fundamentales para la normalización 
        y eficiencia de los algoritmos gráficos computacionales.</i>
    </p>
</div>
""", unsafe_allow_html=True)