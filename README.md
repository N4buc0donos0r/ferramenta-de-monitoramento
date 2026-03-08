🛡️ CyberDefense Monitor & Scanner

Uma ferramenta integrada de Defesa (Blue Team) e Reconhecimento (Red Team) desenvolvida em Python e Streamlit.

📸 Screenshots
[Painel de monitoramento] (prints001.png)

[Scanner de Portas] (prints002.png)
[Detalhes das Portas] (prints003.png)

(Aqui você pode colocar um print da sua ferramenta funcionando depois)

🚀 Funcionalidades

1. Monitoramento de Recursos (Blue Team)

Monitoramento em tempo real de CPU, RAM e Temperatura.

Alertas visuais (Cores invertidas: Alto uso = Vermelho).

Gráfico de histórico de processamento.

Detecção de IP Externo e Hostname.

2. Scanner de Vulnerabilidades (Red Team)

TCP Connect Scan: Verifica portas abertas em alvos específicos.

Identificação visual rápida (Verde = Aberta, Vermelho = Fechada).

Sugestão automática de Gateway/Roteador.

Dicas de segurança baseadas nos resultados.

🛠️ Instalação e Uso

Certifique-se de ter o Python instalado.

Clone o repositório:


git clone [https://github.com/RafaelAraujoVenas/ferramenta-de-monitoramento

Instale as dependências:

pip install -r requirements.txt


Execute a ferramenta:

streamlit run monitor_cyber.py


📱 Acesso Remoto (LAN)

Para acessar pelo celular na mesma rede Wi-Fi, execute com:

streamlit run monitor_cyber.py --server.address 0.0.0.0


⚠️ Aviso Legal

Esta ferramenta foi desenvolvida para fins educacionais e de monitoramento de redes próprias. O uso de scanners de portas em redes de terceiros sem autorização pode ser ilegal. Use com responsabilidade.


Desenvolvido por Rafael Araujo Venas


