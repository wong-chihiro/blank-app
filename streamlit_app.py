import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Título de la aplicación en la web
st.set_page_config(page_title="Chihiro's Stadistic", layout="centered")
st.title("📊 Chihiro's Stadistic")

def resolver_y_graficar_regresion():
    st.markdown("### Calculadora de Regresión Lineal + Gráfica")
    st.info("Tip: Pega tus números separados por espacios o comas.")
    
    # 1. Entrada de datos mediante la interfaz web
    col1, col2 = st.columns(2)
    with col1:
        raw_x = st.text_input("Ingresa los valores de X:", "1 2 3 4 5")
    with col2:
        raw_y = st.text_input("Ingresa los valores de Y:", "2 4 5 4 5")

    if st.button("Calcular Estadística"):
        try:
            # Limpiar y convertir strings a listas de números
            x_coords = [float(i) for i in raw_x.replace(',', ' ').split()]
            y_coords = [float(i) for i in raw_y.replace(',', ' ').split()]

            # Validaciones de seguridad
            if len(x_coords) != len(y_coords):
                st.error(f"¡Error! Tienes {len(x_coords)} valores en X pero {len(y_coords)} en Y. Deben ser iguales.")
                return

            if len(x_coords) < 2:
                st.error("¡Error! Necesitas al menos 2 puntos para definir una línea.")
                return

            # 2. Construcción de matrices para cálculo
            A = np.vstack([x_coords, np.ones(len(x_coords))]).T
            Y = np.array(y_coords).reshape(-1, 1)

            # 3. Cálculo de la Ecuación Normal
            resultado = np.linalg.pinv(A) @ Y
            m = resultado[0][0]
            b = resultado[1][0]

            # 4. Mostrar resultados numéricos en la web
            st.success("### Resultados")
            res_col1, res_col2 = st.columns(2)
            res_col1.metric("Pendiente (m)", f"{m:.4f}")
            res_col2.metric("Intercepto (b)", f"{b:.4f}")
            st.latex(rf"y = {m:.4f}x + {b:.4f}")

            # 5. Generación de la Gráfica
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Graficar puntos originales
            ax.scatter(x_coords, y_coords, color='#FF4B4B', marker='o', s=80, label='Datos Originales')
            
            # Generar puntos para la línea de regresión
            x_pred = np.linspace(min(x_coords), max(x_coords), 100)
            y_pred = m * x_pred + b
            
            # Graficar la línea de regresión
            ax.plot(x_pred, y_pred, color='#1C83E1', linestyle='-', linewidth=2, label=f'Ajuste Lineal')
            
            # Estética de la gráfica
            ax.set_title('Regresión Lineal Simple (Método Matricial)', fontsize=16)
            ax.set_xlabel('Eje X (Variable Independiente)')
            ax.set_ylabel('Eje Y (Variable Dependiente)')
            ax.grid(True, linestyle='--', alpha=0.6)
            ax.legend()
            
            # Ajustar márgenes
            x_margin = (max(x_coords) - min(x_coords)) * 0.1 if len(x_coords) > 1 else 1
            y_margin = (max(y_coords) - min(y_coords)) * 0.1 if len(y_coords) > 1 else 1
            ax.set_xlim(min(x_coords) - x_margin, max(x_coords) + x_margin)
            ax.set_ylim(min(y_coords) - y_margin, max(y_coords) + y_margin)
            
            # Mostrar la gráfica en Streamlit
            st.pyplot(fig)

        except ValueError:
            st.error("Error: Ingresaste un carácter no válido. Usa solo números.")
        except Exception as e:
            st.error(f"Ocurrió un error inesperado: {e}")

# Ejecutar la función
resolver_y_graficar_regresion()