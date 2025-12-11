import streamlit as st
import psutil
import pandas as pd
import socket
import time

# --- FUNÇÕES AUXILIARES ---

def get_ip_address():
    """Descobre o IP real conectando ao Google DNS (sem enviar dados)."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip_local = s.getsockname()[0]
        s.close()
        return ip_local
    except:
        return "127.0.0.1"

def get_cpu_temp():
    """Tenta ler a temperatura da CPU (Linux/Raspberry Pi)."""
    try:
        temps = psutil.sensors_temperatures()
        if not temps: return None
        first_key = list(temps.keys())[0]
        return temps[first_key][0].current
    except:
        return None

def scan_ports(target_ip, ports):
    """Verifica portas abertas via TCP Connect."""
    results = {}
    progress_text = "Escaneando..."
    my_bar = st.progress(0, text=progress_text)
    step = 100 / len(ports)
    
    for i, port in enumerate(ports):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5) 
        
        result = sock.connect_ex((target_ip, port))
        
        if result == 0:
            status = "ABERTA 🔓"
        else:
            status = "Fechada 🔒"
            
        results[port] = status
        sock.close()
        
        my_bar.progress(int((i + 1) * step), text=f"Verificando porta {port}...")
        time.sleep(0.1) 
        
    my_bar.empty()
    return results

# Função para colorir a tabela (NOVO)
def color_status(val):
    if "ABERTA" in val:
        return 'color: #00FF00; font-weight: bold' # Verde Brilhante
    return 'color: #FF4B4B' # Vermelho Streamlit

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="CyberDefense Tool", page_icon="🛡️", layout="wide")

# --- MENU LATERAL ---
st.sidebar.title("🛠️ Menu CyberDefense")
modo = st.sidebar.selectbox("Escolha a Ferramenta", ["Monitoramento Real-Time", "Scanner de Portas"])

st.sidebar.markdown("---")
my_ip = get_ip_address()
st.sidebar.info(f"📍 **Seu IP Local:** {my_ip}")
st.sidebar.caption("Ferramenta de estudo para Defesa Cibernética.")

# =========================================================
# MODO 1: MONITORAMENTO
# =========================================================
if modo == "Monitoramento Real-Time":
    st.title("💻 Monitor de Recursos e Rede")
    st.markdown("---")
    
    # Layout de 4 colunas
    col1, col2, col3, col4 = st.columns(4)
    kpi_cpu = col1.empty()
    kpi_ram = col2.empty()
    kpi_temp = col3.empty()
    kpi_batt = col4.empty()
    
    st.markdown("---")
    
    # Layout para Rede
    net_col1, net_col2 = st.columns(2)
    kpi_host = net_col1.empty()
    kpi_ip = net_col2.empty()

    st.subheader("Atividade da CPU (Tempo Real)")
    chart_placeholder = st.empty()
    cpu_history = []

    try:
        while True:
            # --- CÁLCULOS ---
            batt_str = "N/A"
            temp_str = "N/A"
            temp_delta = 0

            cpu_curr = psutil.cpu_percent(interval=1) 
            ram_curr = psutil.virtual_memory().percent
            
            temp_curr = get_cpu_temp()
            if temp_curr:
                temp_str = f"{temp_curr}°C"
                temp_delta = 75 - temp_curr 

            try:
                batt = psutil.sensors_battery()
                if batt:
                    batt_str = f"{batt.percent}%"
                else:
                    batt_str = "AC Power"
            except:
                batt_str = "N/A"

            hostname = socket.gethostname()

            # --- EXIBIÇÃO ---
            kpi_cpu.metric("Uso CPU", f"{cpu_curr}%", delta=round(cpu_curr - 50, 1), delta_color="inverse")
            kpi_ram.metric("RAM", f"{ram_curr}%", delta=round(ram_curr - 70, 1), delta_color="inverse")
            kpi_temp.metric("Temp CPU", temp_str, delta=round(temp_delta, 1), delta_color="normal")
            kpi_batt.metric("Energia", batt_str)

            kpi_host.metric("Hostname", hostname)
            kpi_ip.metric("IP Externo", my_ip, delta="Online" if my_ip != "127.0.0.1" else "Offline")

            # Gráfico
            cpu_history.append(cpu_curr)
            if len(cpu_history) > 60: cpu_history.pop(0)
            
            chart_placeholder.line_chart(pd.DataFrame(cpu_history, columns=["Carga CPU"]))

    except KeyboardInterrupt:
        pass

# =========================================================
# MODO 2: SCANNER DE PORTAS
# =========================================================
elif modo == "Scanner de Portas":
    st.title("🔫 Scanner de Vulnerabilidades (Portas)")
    st.markdown("---")
    
    st.write("Scanner TCP Connect em portas específicas.")
    
    col_input, col_btn = st.columns([3, 1])
    
    default_target = "127.0.0.1"
    if my_ip != "127.0.0.1":
        default_target = ".".join(my_ip.split('.')[:3]) + ".1"
        
    target = col_input.text_input("IP Alvo:", value=default_target)
    
    ports_to_scan = [21, 22, 23, 53, 80, 443, 3306, 3389, 8080]
    
    if col_btn.button("Iniciar Varredura 🕵️"):
        st.divider()
        st.write(f"🔎 Iniciando em: **{target}**...")
        
        scan_results = scan_ports(target, ports_to_scan)
        
        st.success("Finalizado!")
        
        # Criação do DataFrame
        df_results = pd.DataFrame(list(scan_results.items()), columns=["Porta", "Status"])
        
        # --- MELHORIA VISUAL ---
        # Aplica cores (Verde/Vermelho)
        styled_df = df_results.style.map(color_status, subset=['Status'])
        
        # Usa st.table ou dataframe estático para mostrar tudo de uma vez
        st.write("### Resultados Detalhados:")
        st.dataframe(styled_df, use_container_width=True, hide_index=True)

        if any("ABERTA" in s for s in scan_results.values()):
            st.warning("⚠️ Portas abertas encontradas!")
        else:
            st.success("✅ Nenhuma porta crítica aberta.")