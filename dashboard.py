"""
Port Alder Analytics - dashboard com os dados reais (Streamlit + Pandas + Plotly)
"""
import html
import sqlite3
from contextlib import closing
import re
from collections import Counter
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

try:           # nuvens de palavras
    from wordcloud import STOPWORDS, WordCloud
    TEM_NUVEM = True
except ImportError:                     # sem ela, o painel mostra barras de palavras
    TEM_NUVEM = False

st.set_page_config(page_title="Port Alder Analytics", layout="wide")

AQUI = Path(__file__).resolve().parent
# Aceita scripts na raiz ou nas pastas banco/ e dashboard/.
CANDIDATOS_BANCO = [AQUI / "port_alder.db", AQUI / "banco" / "port_alder.db",
                    AQUI.parent / "banco" / "port_alder.db", AQUI.parent / "port_alder.db"]
BANCO = next((p for p in CANDIDATOS_BANCO if p.is_file()), CANDIDATOS_BANCO[0])
MOEDA = "US$"                          # moeda original do dataset (dólar americano)
MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
         "Jul", "Ago", "Set", "Out", "Nov", "Dez"]

# ---------------------------------------------------------------
# TEMA ESCURO. Cores do PRD: marrom escuro (fundo), vinho e vermelho
# suave (degradês) e bege (texto). DESTAQUE e CLARO são versões mais
# vivas, para os gráficos ficarem legíveis sobre fundo escuro.
# ---------------------------------------------------------------
FUNDO, CARTAO, BORDA, TEXTO = "#241214", "#33191C", "#5A2D33", "#F5F0E5"
VINHO, VERMELHO = "#86272B", "#B5484C"
DESTAQUE, CLARO = "#E4605C", "#F2B8A8"
VERDE, AREIA = "#5FB08A", "#C9A66B"

# Template do Plotly: todo gráfico criado com px herda fundo transparente,
# texto bege, grades discretas, legenda no topo e esta sequência de cores.
_tpl = go.layout.Template(pio.templates["plotly_dark"])
_tpl.layout.update(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Poppins, Segoe UI, sans-serif", color=TEXTO),
    colorway=[DESTAQUE, CLARO, AREIA, VERDE, TEXTO],
    xaxis=dict(gridcolor="rgba(255,255,255,.10)", zerolinecolor="rgba(255,255,255,.18)"),
    yaxis=dict(gridcolor="rgba(255,255,255,.10)", zerolinecolor="rgba(255,255,255,.18)"),
    title=dict(font=dict(size=16), y=0.97, yanchor="top"), margin=dict(l=10, r=10, t=90, b=10),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0))
pio.templates["portalder"] = _tpl
px.defaults.template = "portalder"      # gráficos criados com px
pio.templates.default = "portalder"     # gráficos criados com go.Figure (Sankey)

# CSS. Regras feitas para NÃO depender do tema do Streamlit: sem variáveis CSS,
# com o prefixo ".stApp" e "!important", e com cada cartão tendo o PRÓPRIO fundo
# escuro. Assim o texto continua legível mesmo se o tema do Streamlit for claro.
_css = """
* { scrollbar-width: thin; scrollbar-color: #5A2D33 #1B0E10; }

/* FUNDO escuro em todas as camadas (cada versão do Streamlit pinta em um lugar) */
html, body { background: #241214 !important; }
.stApp, [data-testid="stApp"] {
  background:
    radial-gradient(900px 520px at 10% 108%, rgba(228,64,84,.60), transparent 62%),
    radial-gradient(800px 480px at 105% -8%, rgba(134,39,43,.55), transparent 60%),
    radial-gradient(600px 380px at 60% 115%, rgba(228,96,92,.30), transparent 65%),
    #241214 !important;
  background-attachment: fixed !important;
  color: #F5F0E5 !important;
  font-family: 'Poppins', 'Segoe UI', system-ui, sans-serif;
}
[data-testid="stAppViewContainer"], [data-testid="stMain"], section.main, .main,
[data-testid="stHeader"], [data-testid="stBottom"] { background: transparent !important; }
[data-testid="stAppDeployButton"], .stDeployButton { display: none; }

/* TEXTO claro em tudo o que está no fundo escuro */
.stApp p, .stApp label, .stApp li, .stApp span, .stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp [data-testid="stMarkdownContainer"] *,
.stApp [data-testid="stWidgetLabel"] *, [data-testid="stSidebar"] * { color: #F5F0E5 !important; }
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] * {
  color: #CDBFBB !important; }

/* BARRA LATERAL */
[data-testid="stSidebar"] { background: rgba(24,10,12,.94) !important;
  border-right: 1px solid rgba(255,255,255,.12); border-radius: 0 28px 28px 0; }
[data-testid="stSidebarContent"], [data-testid="stSidebarHeader"] { background: transparent !important; }

/* CAMPOS (listas e caixas): fundo bege + texto marrom escuro, sempre juntos */
.stApp [data-baseweb="select"] > div, .stApp [data-baseweb="select"] > div *,
.stApp [data-baseweb="input"], .stApp [data-baseweb="input"] *,
.stApp [data-baseweb="base-input"], .stApp [data-baseweb="base-input"] * {
  background-color: #F5F0E5 !important; color: #321A1D !important; }
.stApp [data-baseweb="select"] svg { fill: #321A1D !important; }
.stApp input::placeholder { color: #7A6A66 !important; opacity: 1; }
.stApp [data-baseweb="tag"], .stApp [data-baseweb="tag"] *,
.stApp [data-baseweb="select"] [data-baseweb="tag"],
.stApp [data-baseweb="select"] [data-baseweb="tag"] * {
  background-color: #B5484C !important; color: #fff !important; }
.stApp [data-baseweb="tag"] svg, .stApp [data-baseweb="select"] [data-baseweb="tag"] svg {
  fill: #fff !important; }
ul[role="listbox"], [data-baseweb="menu"] { background: #2B1519 !important; }
ul[role="listbox"] li, [data-baseweb="menu"] li { color: #F5F0E5 !important; }

/* BOTÃO DE DOWNLOAD */
.stApp [data-testid="stDownloadButton"] button { background: #86272B !important;
  border: 1px solid rgba(255,255,255,.22) !important; border-radius: 12px !important; }
.stApp [data-testid="stDownloadButton"] button * { color: #F5F0E5 !important; }

/* CARTÕES: fundo escuro próprio (legíveis em qualquer tema) */
.stApp [data-testid="stMetric"] { background: rgba(46,22,25,.92) !important;
  border: 1px solid rgba(255,255,255,.16) !important; border-radius: 20px !important;
  padding: 16px 18px !important; }
.stApp [data-testid="stMetricLabel"], .stApp [data-testid="stMetricLabel"] * {
  color: #D9CCC8 !important; font-size: .8rem !important; }
.stApp [data-testid="stTooltipIcon"] svg, .stApp [data-testid="stMetricLabel"] svg {
  color: #F5F0E5 !important; fill: #F5F0E5 !important; opacity: .9 !important; }
.stApp [data-testid="stMetricValue"], .stApp [data-testid="stMetricValue"] * {
  color: #FF8A84 !important; font-weight: 600 !important; font-size: 1.35rem !important;
  white-space: nowrap !important; overflow: visible !important; text-overflow: clip !important; }
.stApp [data-testid="stPlotlyChart"] { background: rgba(46,22,25,.92) !important;
  border: 1px solid rgba(255,255,255,.16) !important; border-radius: 22px !important;
  padding: 8px !important; box-sizing: border-box !important; overflow: hidden !important; }
.stApp [data-testid="stDataFrame"] { border-radius: 18px; overflow: hidden;
  border: 1px solid rgba(255,255,255,.16); }
.stApp [data-testid="stExpander"] { background: rgba(46,22,25,.6) !important;
  border: 1px solid rgba(255,255,255,.16) !important; border-radius: 16px !important; }
.stApp [data-testid="stAlert"] { background: rgba(46,22,25,.92) !important;
  border: 1px solid rgba(255,255,255,.22) !important; border-radius: 14px !important; }

/* FAIXA DE DESTAQUE (hero) */
.stApp .hero { background: linear-gradient(120deg, #B5484C 0%, #86272B 55%, #33191C 100%);
  border-radius: 26px; padding: 28px 32px; margin-bottom: 14px;
  box-shadow: 0 10px 30px rgba(0,0,0,.28); }
.stApp .hero h1 { margin: 0 0 6px; padding: 0; font-size: 2rem; color: #fff !important; }
.stApp .hero p { margin: 0; max-width: 680px; color: #F5E3DC !important; font-size: .95rem; }

/* "EM RESUMO": frase simples com o principal resultado da seção */
.stApp .resumo { background: rgba(46,22,25,.92); border: 1px solid rgba(255,255,255,.16);
  border-left: 4px solid #E4605C; border-radius: 16px; padding: 14px 18px;
  margin: 0 0 18px; line-height: 1.55; }
.stApp .resumo, .stApp .resumo * { color: #F5F0E5 !important; }
.stApp .resumo b { color: #fff !important; }

/* AVALIAÇÕES EM BALÕES: painel escuro com pontilhado vermelho e cartões brancos */
.stApp .rev-painel { position: relative; overflow: hidden; background: #0F0A0B;
  border-radius: 26px; padding: 30px 28px 38px; border: 1px solid rgba(255,255,255,.10); }
.stApp .rev-painel::before { content: ""; position: absolute; inset: 0;
  background-image: radial-gradient(circle, rgba(232,40,70,.75) 1.4px, transparent 1.7px);
  background-size: 12px 12px;
  -webkit-mask-image: radial-gradient(ellipse at 15% 100%, #000 0%, transparent 70%);
  mask-image: radial-gradient(ellipse at 15% 100%, #000 0%, transparent 70%); }
.stApp .rev-grid { position: relative; display: grid; gap: 34px 26px;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); }
.stApp .rev-card { position: relative; background: #fff; border-radius: 22px;
  padding: 18px 22px 16px; box-shadow: 0 10px 26px rgba(0,0,0,.40); }
.stApp .rev-card::after { content: ""; position: absolute; left: 38px; bottom: -15px;
  border-style: solid; border-width: 16px 14px 0 0;
  border-color: #fff transparent transparent transparent; }
.stApp .rev-card .rev-head { display: flex; align-items: center; gap: 12px; margin-bottom: 10px; }
.stApp .rev-card .av { width: 40px; height: 40px; border-radius: 50%; background: #1B1B1B;
  flex: none; display: flex; align-items: center; justify-content: center; }
.stApp .rev-card .av.verm { background: #D7263D; }
.stApp .rev-card .rev-nome { color: #D7263D !important; font-weight: 600; flex: 1; line-height: 1.2; }
.stApp .rev-card .rev-stars { letter-spacing: 2px; font-size: 1.05rem; white-space: nowrap; }
.stApp .rev-card .rev-stars .cheia { color: #D7263D !important; }
.stApp .rev-card .rev-stars .vazia { color: #DADADA !important; }
.stApp .rev-card .rev-texto, .stApp .rev-card .rev-texto * { color: #222 !important;
  font-size: .92rem; line-height: 1.5; }
.stApp .rev-card .rev-texto b { color: #111 !important; }
.stApp .rev-card .rev-rodape { color: #7A7A7A !important; font-size: .74rem; margin-top: 10px; }

/* RODAPÉ: fonte dos dados e aviso de dados sintéticos */
.stApp .rodape { margin-top: 40px; padding: 16px 20px; border-top: 1px solid rgba(255,255,255,.16);
  font-size: .8rem; line-height: 1.6; }
.stApp .rodape, .stApp .rodape * { color: #CDBFBB !important; }
.stApp .rodape a { color: #FF8A84 !important; }

/* CELULAR: telas estreitas (colunas do Streamlit já empilham sozinhas) */
@media (max-width: 768px) {
  .stApp .hero { padding: 18px 18px; border-radius: 18px; }
  .stApp .hero h1 { font-size: 1.4rem; }
  .stApp .hero p { font-size: .85rem; }
  .stApp .resumo { padding: 12px 14px; font-size: .9rem; }
  .stApp [data-testid="stMetric"] { padding: 12px 14px !important; }
  .stApp [data-testid="stMetricValue"], .stApp [data-testid="stMetricValue"] * {
    font-size: 1.15rem !important; }
  .stApp .rev-painel { padding: 18px 12px 26px; border-radius: 18px; }
  .stApp .rev-grid { grid-template-columns: 1fr; gap: 28px 0; }
  .stApp .rev-card { padding: 14px 16px 12px; }
  [data-testid="stSidebar"] { border-radius: 0; }
}
"""
st.markdown(f"<style>{_css}</style>", unsafe_allow_html=True)


# ===============================================================
# 1) FUNÇÕES AUXILIARES (formatação e blocos de tela)
# ===============================================================
def esc(texto):
    """Texto seguro para HTML. Troca '$' porque o Streamlit leria dois '$'
    no mesmo texto como uma fórmula matemática."""
    return (html.escape(str(texto)).replace("\n", " ").replace("$", "&#36;"))


def hero(titulo, texto):
    """Faixa de destaque no topo da seção. translate="no" pede ao navegador
    para não traduzir este bloco (a tradução automática costuma quebrar o React)."""
    st.markdown(f'<div class="hero" translate="no"><h1>{esc(titulo)}</h1>'
                f'<p>{esc(texto)}</p></div>', unsafe_allow_html=True)


def resumo(texto_html):
    """Caixa 'Em resumo' com uma frase simples. Recebe HTML já escapado."""
    st.markdown(f'<div class="resumo" translate="no"><b>Em resumo:</b> {texto_html}</div>',
                unsafe_allow_html=True)


def moeda(v):                       # 1234567 -> "US$ 1.234.567"
    return f"{MOEDA} {v:,.0f}".replace(",", ".")


def moeda_curta(v):                 # 20412345 -> "US$ 20,4 mi" (cabe no cartão)
    if abs(v) >= 1e6:
        return f"{MOEDA} {v / 1e6:.1f} mi".replace(".", ",")
    return moeda(v)


def pct(v):                         # 0.707 -> "70,7%"
    return f"{v * 100:.1f}%".replace(".", ",")


def dec(v, casas=2):                # 3.314 -> "3,31"
    return f"{v:.{casas}f}".replace(".", ",")


def inteiro(v):                     # 1442 -> "1.442"
    return f"{int(v):,}".replace(",", ".")


def rodape():
    """Fonte dos dados e aviso de dados sintéticos (exigidos pelo enunciado)."""
    st.markdown(
        '<div class="rodape" translate="no"><b>Fonte dos dados:</b> conjunto sintético '
        '“Nice Rooms: Hotel Revenue, MARS and Reviews” (licença CC BY 4.0), disponível '
        '<a href="https://www.kaggle.com/datasets/crissymoon/nice-rooms-hotel-revenue-rate-intelligence" '
        'target="_blank">no Kaggle</a>.<br><b>Moeda:</b> os valores estão em dólares '
        'americanos (US&#36;), a moeda original do conjunto de dados, sem conversão.<br>'
        '<b>Aviso:</b> os dados são fictícios. Hotéis, '
        'hóspedes e avaliações foram gerados por simulação, e as conclusões valem apenas '
        'para Port Alder, não para o mercado hoteleiro real.</div>', unsafe_allow_html=True)


def parar():
    """Interrompe a página (quando não há dados) sem perder o rodapé."""
    rodape()
    st.stop()


def rgba(hexcor, alfa):                 # "#E4605C", 0.5 -> "rgba(228,96,92,0.5)"
    h = hexcor.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alfa})"


def baixar(alvo, df, nome, rotulo="Baixar tabela (CSV)"):
    """Botão para baixar uma tabela em CSV (abre certo no Excel, com acentos)."""
    alvo.download_button(rotulo, df.to_csv(index=False).encode("utf-8-sig"),
                         file_name=nome, mime="text/csv")


# ---------------------------------------------------------------
# Tradução dos textos que vêm do dataset em inglês
# ---------------------------------------------------------------
SENTIMENTO_PT = {"positive": "Positivo", "negative": "Negativo",
                 "mixed": "Misto", "neutral": "Neutro"}
SEGMENTO_PT = {"business": "Negócios", "leisure": "Lazer", "family": "Família",
               "couple": "Casal", "couples": "Casal", "solo": "Viajante solo",
               "group": "Grupo", "groups": "Grupo", "corporate": "Corporativo"}
# (trecho em inglês, tradução). A ordem importa: vale a primeira que combinar.
CENARIOS_PT = [("wifi", "Wi-Fi e conectividade"), ("wi-fi", "Wi-Fi e conectividade"),
               ("connectivity", "Wi-Fi e conectividade"), ("check-in", "Espera no check-in"),
               ("checkin", "Espera no check-in"), ("billing", "Cobranças e pagamentos"),
               ("charge", "Cobranças e pagamentos"), ("payment", "Cobranças e pagamentos"),
               ("breakfast", "Café da manhã e alimentação"), ("food", "Café da manhã e alimentação"),
               ("noise", "Barulho e qualidade do sono"), ("sleep", "Barulho e qualidade do sono"),
               ("location", "Localização e acesso"), ("problem", "Resolução de problemas"),
               ("resolution", "Resolução de problemas"), ("condition", "Condições dos quartos"),
               ("clean", "Limpeza"), ("group", "Viagens em grupo ou família"),
               ("family", "Viagens em grupo ou família"), ("expectation", "Estadia acima das expectativas"),
               ("exceed", "Estadia acima das expectativas")]


def trad_sentimento(v):
    return SENTIMENTO_PT.get(str(v).strip().lower(), v) if pd.notna(v) else v


def trad_segmento(v):
    return SEGMENTO_PT.get(str(v).strip().lower(), v) if pd.notna(v) else v


def trad_cenario(v):
    """Traduz o nome do cenário pelo trecho que ele contém; sem correspondência, mantém."""
    if pd.isna(v):
        return v
    baixo = str(v).lower()
    for trecho, pt in CENARIOS_PT:
        if trecho in baixo:
            return pt
    return v


# Palavras que não dizem nada sobre a estadia (artigos, "hotel", "room"...)
PARAR_BASE = {"the", "and", "was", "were", "for", "with", "that", "this", "but", "not",
              "you", "your", "our", "are", "had", "have", "has", "from", "they", "their",
              "very", "all", "out", "when", "what", "which", "who", "its", "it's", "than",
              "then", "there", "been", "being", "into", "about", "just", "can", "did",
              "does", "don't", "didn't", "i'm", "we're", "she", "him", "her", "his"}
PARAR_HOTEL = {"hotel", "room", "rooms", "stay", "stayed", "night", "nights", "would",
               "could", "will", "get", "got", "one", "also", "even", "really", "much", "told"}
PARAR = (set(STOPWORDS) if TEM_NUVEM else PARAR_BASE) | PARAR_HOTEL


def palavras_frequentes(texto, n=15):
    """Plano B das nuvens: as n palavras mais citadas (sem biblioteca extra)."""
    palavras = re.findall(r"[a-z']+", texto.lower())
    cont = Counter(w for w in palavras if len(w) > 2 and w not in PARAR)
    return pd.DataFrame(cont.most_common(n), columns=["Palavra", "Menções"])


@st.cache_data
def gerar_nuvem(texto, tom):
    """Desenha a nuvem de palavras (imagem com fundo transparente)."""
    cores = (["#5FB08A", "#9CCDB3", "#F5F0E5", "#C9A66B"] if tom == "pos"
             else ["#E4605C", "#F2B8A8", "#F5F0E5", "#C9A66B"])

    def cor(word=None, font_size=None, **_):
        return cores[sum(map(ord, word)) % len(cores)]

    nuvem = WordCloud(width=700, height=380, mode="RGBA", background_color=None,
                      stopwords=PARAR, color_func=cor, max_words=70,
                      collocations=False, random_state=1).generate(texto)
    return nuvem.to_array()


def multi(alvo, rotulo, opcoes, vazio, **kw):
    """multiselect com texto em português quando nada está escolhido.
    Se a versão do Streamlit não aceitar 'placeholder', usa o texto padrão."""
    try:
        return alvo.multiselect(rotulo, opcoes, placeholder=vazio, **kw)
    except TypeError:
        return alvo.multiselect(rotulo, opcoes, **kw)


def mostrar(alvo, fig):
    """Desenha o gráfico dentro de 'alvo' (uma coluna ou st).
    - Margem de cima maior quando há legenda: ela pode quebrar em 2 linhas e
      não pode subir por cima do título.
    - Barra de ferramentas escondida: ela cobria o título ao passar o mouse."""
    fig.update_layout(margin=dict(t=125 if fig.layout.showlegend else 90))
    alvo.plotly_chart(fig, theme=None, config={"displayModeBar": False})


def escopo(df):
    """Diz de quais hotéis são os dados de um gráfico, conforme os filtros."""
    n = df["hotel"].nunique()
    if n == len(todos_hoteis):
        return "todos os hotéis"
    if n == 1:
        return html.escape(df["hotel"].iloc[0])
    return f"{n} hotéis selecionados"


def titulo(texto, df):
    """Título do gráfico em duas linhas: o texto e, em letra menor, os hotéis
    e o período considerados (PRD 10.14: apresentar período e filtros)."""
    return f"{texto}<br><sup>{escopo(df)} · {ini:%d/%m/%Y} a {fim:%d/%m/%Y}</sup>"


def estrelas(n):
    """Escala 0-5 com meia estrela. A nota vai para a meia estrela mais próxima
    (4,3 vira 4 e meia; 4,8 vira 5). A nota exata aparece ao lado."""
    if pd.isna(n):
        return "sem avaliações"
    cheias, meia = divmod(int(round(n * 2)), 2)
    return "★" * cheias + ("½" if meia else "") + "☆" * (5 - cheias - meia) + f" {dec(n, 2)}"


def recomendacao(ari, mpi):
    """Leitura estratégica simples, a partir do índice de preço (ARI) e de
    ocupação (MPI). É uma regra prática, não uma previsão."""
    if ari >= 100 and mpi >= 100:
        return "Preço e ocupação acima do grupo: manter o posicionamento e testar pequenas altas."
    if ari >= 100:
        return "Cobra mais que o grupo, mas vende menos quartos: avaliar baixar o preço nos dias fracos."
    if mpi >= 100:
        return "Enche mais que o grupo com preço menor: há espaço para subir o preço."
    return "Abaixo do grupo em preço e ocupação: rever produto, canais de venda e promoções."


AVATAR = ('<svg viewBox="0 0 24 24" width="20" height="20" fill="#fff">'
          '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8z"/></svg>')


def cartao_avaliacao(r, i):
    """Um balão de avaliação (HTML). Fica numa linha só, sem linhas em branco,
    para o Streamlit não interpretar como Markdown."""
    nota = int(r["rating"])
    estrelas_html = (f'<span class="cheia">{"★" * nota}</span>'
                     f'<span class="vazia">{"★" * (5 - nota)}</span>')
    avatar = f'<div class="av{" verm" if i % 2 else ""}">{AVATAR}</div>'
    cenario = f" · {esc(r['label'])}" if pd.notna(r["label"]) else ""
    pe = f"Estadia {r['stay_date']:%m/%Y} · canal: {esc(r['channel'])}{cenario}"
    return (f'<div class="rev-card"><div class="rev-head">{avatar}'
            f'<span class="rev-nome">{esc(r["hotel"])}</span>'
            f'<span class="rev-stars">{estrelas_html}</span></div>'
            f'<div class="rev-texto"><b>{esc(r["title"])}</b><br>{esc(r["text"])}</div>'
            f'<div class="rev-rodape">{pe}</div></div>')


# ===============================================================
# 2) CARREGAR OS DADOS (uma vez só, graças ao cache)
# ===============================================================
@st.cache_data
def carregar(caminho_banco, versao_banco):
    # A versão (data de alteração e tamanho) invalida o cache após recriar o banco.
    # mode=ro impede que o painel altere o banco ou crie um arquivo vazio.
    uri = Path(caminho_banco).resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as con:
        con.execute("BEGIN")

        def ler(nome):
            tabelas = {"hotels", "daily_market", "rate_decisions", "reviews", "review_scenarios"}
            if nome not in tabelas:
                raise ValueError(f"Tabela desconhecida: {nome}")
            return pd.read_sql_query(f'SELECT * FROM "{nome}"', con)

        # Tabela de "dicionário": liga hotel_id ao nome e à categoria (tier)
        hoteis = (ler("hotels")[["hotel_id", "name", "tier"]]
                  .rename(columns={"name": "hotel", "tier": "categoria"}))

        diario = ler("daily_market").rename(
            columns={"hotel_name": "hotel", "tier": "categoria"})
        diario["date"] = pd.to_datetime(diario["date"])
        # RevPAR do grupo de concorrentes x quartos: serve para o RGI agregado
        diario["cs_rec"] = diario["comp_set_revpar"] * diario["rooms_available"]
        # Índices de preço (ARI) e de ocupação (MPI) já vêm prontos no dataset.
        # Para juntar vários dias, ponderamos: ARI pelos quartos vendidos, MPI pelos disponíveis.
        diario["ari_w"] = diario["ari"] * diario["rooms_sold"]
        diario["mpi_w"] = diario["mpi"] * diario["rooms_available"]

        decisoes = ler("rate_decisions").merge(hoteis, on="hotel_id")
        decisoes["week_start"] = pd.to_datetime(decisoes["week_start"])
        decisoes["year"] = decisoes["week_start"].dt.year

        aval = ler("reviews").merge(hoteis, on="hotel_id")
        aval["stay_date"] = pd.to_datetime(aval["stay_date"])
        aval["year"] = aval["stay_date"].dt.year
        # traz o nome legível do cenário (ex.: "Breakfast and food")
        aval = aval.merge(ler("review_scenarios")[["scenario_id", "label"]],
                          on="scenario_id", how="left")
        # tradução dos textos da interface (os comentários originais ficam em inglês)
        aval["label"] = aval["label"].map(trad_cenario)
        aval["sentiment"] = aval["sentiment"].map(trad_sentimento)
        if "segment" in aval.columns:
            aval["segment"] = aval["segment"].map(trad_segmento)
        return diario, decisoes, aval


if not BANCO.is_file():
    st.error("Banco de dados não encontrado. Execute primeiro python banco.py (ou python banco/banco.py).")
    parar()

try:
    info = BANCO.stat()
    diario, decisoes, aval = carregar(str(BANCO), (info.st_mtime_ns, info.st_size))
except (sqlite3.Error, pd.errors.DatabaseError, OSError, ValueError, KeyError) as erro:
    st.error(f"Não foi possível ler o banco SQLite: {erro}. Confira os dados e execute banco.py novamente.")
    parar()


# ===============================================================
# 3) CÁLCULOS (fórmulas do PRD): somar ANTES de dividir
# ===============================================================
SOMAS = ["rooms_available", "rooms_sold", "room_revenue", "cs_rec", "ari_w", "mpi_w"]


def metricas(t):
    t = t.copy()
    t["ocupacao"] = t["rooms_sold"] / t["rooms_available"]
    t["adr"] = t["room_revenue"] / t["rooms_sold"]
    t["revpar"] = t["room_revenue"] / t["rooms_available"]
    t["rgi"] = t["revpar"] / (t["cs_rec"] / t["rooms_available"]) * 100
    t["ari"] = t["ari_w"] / t["rooms_sold"]            # índice de preço
    t["mpi"] = t["mpi_w"] / t["rooms_available"]       # índice de ocupação
    return t


def por(df, chaves):            # indicadores por grupo (hotel, mês, ano...)
    return metricas(df.groupby(chaves, as_index=False)[SOMAS].sum())


def total(df):                  # indicadores do conjunto inteiro
    return metricas(df[SOMAS].sum().to_frame().T).iloc[0]


# ===============================================================
# 4) FILTROS (barra lateral). Lista vazia = "todos".
# ===============================================================
todos_hoteis = sorted(diario["hotel"].unique())
todas_cats = sorted(diario["categoria"].unique())
anos = sorted(int(a) for a in diario["year"].unique())
dmin, dmax = diario["date"].min().date(), diario["date"].max().date()

st.sidebar.title("Port Alder Analytics")
secao = st.sidebar.radio("Seção", ["Visão geral", "Desempenho dos hotéis",
                                   "Estratégias de preços",
                                   "Avaliações dos hóspedes",
                                   "Eventos e projeções"])
st.sidebar.header("Filtros")
hotel_sel = multi(st.sidebar, "Hotel", todos_hoteis, "Todos os hotéis")
cat_sel = multi(st.sidebar, "Categoria", todas_cats, "Todas as categorias")
ano_sel = st.sidebar.multiselect("Ano", anos, default=anos)
# Período: barra deslizante com duas pontas (início e fim)
periodo = st.sidebar.slider("Período", min_value=dmin, max_value=dmax,
                            value=(dmin, dmax), format="DD/MM/YYYY")
ini, fim = pd.Timestamp(periodo[0]), pd.Timestamp(periodo[1])

with st.sidebar.expander("O que significam os termos?"):
    st.markdown(
        "**Ocupação**: de cada 100 quartos disponíveis, quantos foram vendidos.\n\n"
        "**Diária média (ADR)**: preço médio cobrado por quarto vendido.\n\n"
        "**RevPAR**: receita dividida por todos os quartos disponíveis, vendidos ou "
        "não. Mostra quanto cada quarto rende.\n\n"
        "**RGI**: compara o RevPAR do hotel com o dos concorrentes. 100 = igual; "
        "acima de 100 = melhor; abaixo = pior.\n\n"
        "**ARI**: compara a diária média do hotel com a dos concorrentes "
        "(índice de preço). 100 = igual.\n\n"
        "**MPI**: compara a ocupação do hotel com a dos concorrentes "
        "(índice de ocupação). 100 = igual.\n\n"
        "**MARS**: tarifa de referência do mercado, calculada no próprio conjunto de "
        "dados a partir dos preços dos concorrentes (veja o README do dataset).\n\n"
        "**Nota**: avaliação do hóspede, de 1 a 5 estrelas.")


st.sidebar.caption("Dados fictícios (dataset sintético). Valores em US dólares. "
                   "A fonte está no rodapé.")


def filtrar(df, col_data):
    ok = (df["hotel"].isin(hotel_sel or todos_hoteis)
          & df["categoria"].isin(cat_sel or todas_cats)
          & df["year"].isin(ano_sel)
          & df[col_data].between(ini, fim))
    return df[ok]


d = filtrar(diario, "date")           # finanças
p = filtrar(decisoes, "week_start")   # decisões de preço
a = filtrar(aval, "stay_date")        # avaliações

TEXTOS = {
    "Visão geral": "Quanto os hotéis de Port Alder ganham, quanto ocupam e como "
                   "isso muda ao longo do tempo.",
    "Desempenho dos hotéis": "Como cada hotel se sai em comparação com os concorrentes?",
    "Estratégias de preços": "As mudanças semanais de preço estão dando resultado?",
    "Avaliações dos hóspedes": "A satisfação dos hóspedes acompanha o desempenho "
                               "financeiro dos hotéis?",
    "Eventos e projeções": "Os eventos da cidade mudam os resultados? E como pode ser "
                           "o próximo ano, sob hipóteses claras?",
}
hero(secao, TEXTOS[secao])

if d.empty:
    st.warning("Nenhum registro para esses filtros. "
               "Troque o hotel, a categoria, o ano ou o período.")
    parar()


# ===============================================================
# 5) SEÇÕES
# ===============================================================
if secao == "Visão geral":
    t = total(d)
    nota = a["rating"].mean()
    hoteis_df = por(d, ["hotel", "categoria"]).sort_values("revpar")
    melhor = hoteis_df.iloc[-1]

    resumo(f"no período escolhido, os hotéis venderam <b>{pct(t['ocupacao'])}</b> dos "
           f"quartos, cobrando em média <b>{esc(moeda(t['adr']))}</b> por diária. Cada "
           f"quarto disponível rendeu <b>{esc(moeda(t['revpar']))}</b>. O hotel que mais "
           f"rende por quarto é <b>{esc(melhor['hotel'])}</b> "
           f"({esc(moeda(melhor['revpar']))}).")

    c = st.columns(6)
    c[0].metric("Receita de hospedagem", moeda_curta(t["room_revenue"]),
                help="Soma das diárias vendidas no período. Não inclui receitas extras "
                     "(restaurante, serviços).")
    c[1].metric("Ocupação", pct(t["ocupacao"]),
                help="De cada 100 quartos disponíveis, quantos foram vendidos.")
    c[2].metric("Diária média (ADR)", moeda(t["adr"]),
                help="Preço médio cobrado por quarto vendido.")
    c[3].metric("Receita por quarto (RevPAR)", moeda(t["revpar"]),
                help="Receita dividida por todos os quartos disponíveis, vendidos ou não.")
    c[4].metric("Índice vs. concorrentes (RGI)", dec(t["rgi"], 1),
                help="100 = igual aos concorrentes. Acima de 100 = melhor que eles.")
    c[5].metric("Nota média", "–" if pd.isna(nota) else dec(nota),
                help="Média das notas dos hóspedes, de 1 a 5.")

    g1 = px.bar(hoteis_df, x="revpar", y="hotel", orientation="h",
                title=titulo("Quanto cada quarto rende, por hotel (RevPAR)", d),
                color_discrete_sequence=[DESTAQUE],
                labels={"revpar": "RevPAR", "hotel": ""})
    g1.update_xaxes(tickprefix=f"{MOEDA} ")

    col1, col2 = st.columns(2)
    mostrar(col1, g1)

    # Ocupação mês a mês. O gráfico fica numa "gaveta" (container) e o seletor em
    # outra: assim o seletor aparece ABAIXO do gráfico, mesmo sendo lido antes dele.
    area_grafico = col2.container()
    area_seletor = col2.container()
    modo = area_seletor.radio("Ver ocupação", ["Todos juntos", "Cada hotel"],
                              horizontal=True)
    if modo == "Todos juntos":
        mensal = por(d, ["year", "month"])
        mensal["Ano"] = mensal["year"].astype(str)
        mensal["Ocupação (%)"] = mensal["ocupacao"] * 100
        g2 = px.line(mensal, x="month", y="Ocupação (%)", color="Ano", markers=True,
                     title=titulo("Ocupação mês a mês (% dos quartos vendidos)", d),
                     color_discrete_sequence=[CLARO, DESTAQUE, TEXTO])
        g2.update_xaxes(tickmode="array", tickvals=list(range(1, 13)),
                        ticktext=MESES, title="")
    else:
        # Mapa de calor: uma linha por hotel, uma coluna por mês
        mh = por(d, ["hotel", "month"])
        calor = (mh.pivot(index="hotel", columns="month", values="ocupacao") * 100
                 ).reindex(columns=range(1, 13))
        calor.columns = MESES
        g2 = px.imshow(calor, text_auto=".0f", aspect="auto",
                       title=titulo("Ocupação (%) de cada hotel, mês a mês", d),
                       color_continuous_scale=["#4A2429", DESTAQUE])
        area_seletor.caption("Cada quadrado é a ocupação do hotel naquele mês; "
                             "quanto mais forte a cor, maior a ocupação."
                             + (" Mostra a média dos anos selecionados." if len(ano_sel) > 1 else ""))
    mostrar(area_grafico, g2)

    por_ano = por(d, ["year"]).sort_values("year")
    st.subheader("Ano contra ano")
    # crescimento sobre o ano anterior (só faz sentido com 2 anos ou mais)
    tab_ano = pd.DataFrame({
        "Ano": por_ano["year"].astype(str), "Receita": por_ano["room_revenue"],
        "Ocupação (%)": por_ano["ocupacao"] * 100, "Diária média": por_ano["adr"],
        "RevPAR": por_ano["revpar"],
        "Receita vs. ano anterior (%)": por_ano["room_revenue"].pct_change() * 100,
        "RevPAR vs. ano anterior (%)": por_ano["revpar"].pct_change() * 100})
    st.dataframe(tab_ano, hide_index=True,
                 column_config={
                     "Receita": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                     "Ocupação (%)": st.column_config.NumberColumn(format="%.1f%%"),
                     "Diária média": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                     "RevPAR": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                     "Receita vs. ano anterior (%)": st.column_config.NumberColumn(format="%.1f%%"),
                     "RevPAR vs. ano anterior (%)": st.column_config.NumberColumn(format="%.1f%%")})
    st.caption("A variação sobre o ano anterior só aparece quando dois ou mais anos "
               "estão selecionados. Se o período filtrado cobre partes diferentes de "
               "cada ano, a comparação pode distorcer.")
    baixar(st, tab_ano, "ano_contra_ano.csv")

elif secao == "Desempenho dos hotéis":
    h = por(d, ["hotel", "categoria"]).sort_values("rgi", ascending=False)
    h = h.reset_index(drop=True)
    h["nota"] = h["hotel"].map(a.groupby("hotel")["rating"].mean())

    if len(h) > 1:
        acima = int((h["rgi"] > 100).sum())
        resumo(f"<b>{acima} de {len(h)}</b> hotéis vendem melhor que seus concorrentes "
               f"(RGI acima de 100). O melhor é <b>{esc(h.iloc[0]['hotel'])}</b> "
               f"(RGI {dec(h.iloc[0]['rgi'], 1)}) e o que mais precisa de atenção é "
               f"<b>{esc(h.iloc[-1]['hotel'])}</b> (RGI {dec(h.iloc[-1]['rgi'], 1)}).")
    else:
        resumo(f"<b>{esc(h.iloc[0]['hotel'])}</b> tem RGI de <b>{dec(h.iloc[0]['rgi'], 1)}</b> "
               "(100 = igual aos concorrentes).")

    # Barras horizontais: os nomes dos hotéis ficam legíveis. O Plotly desenha a
    # primeira barra embaixo, por isso ordenamos do menor para o maior.
    g1 = px.bar(h.sort_values("rgi"), x="rgi", y="hotel", orientation="h",
                title=titulo("Desempenho contra os concorrentes (RGI)", d),
                color_discrete_sequence=[DESTAQUE], labels={"rgi": "RGI", "hotel": ""})
    g1.add_vline(x=100, line_dash="dash", line_color=CLARO)
    g2 = px.bar(h.sort_values("ocupacao"), x="ocupacao", y="hotel", orientation="h",
                title=titulo("Ocupação por hotel (% dos quartos vendidos)", d),
                color_discrete_sequence=[CLARO],
                labels={"ocupacao": "Ocupação", "hotel": ""})
    g2.update_xaxes(tickformat=".0%")
    col1, col2 = st.columns(2)
    mostrar(col1, g1)
    mostrar(col2, g2)
    st.caption("Como ler o RGI: a linha tracejada é 100 (igual ao grupo de "
               "concorrentes). Barra que passa da linha = hotel melhor que o grupo.")

    # Mapa de posicionamento: preço x ocupação contra os concorrentes (quadrantes)
    q = h.copy()
    q["conf"] = (q["ari"] * q["mpi"] / 100 - q["rgi"]).abs()
    g3 = px.scatter(q, x="ari", y="mpi", color="categoria", text="hotel",
                    hover_name="hotel",
                    title=titulo("Mapa de posicionamento: preço x ocupação, contra os concorrentes", d),
                    labels={"ari": "Índice de preço (100 = igual aos concorrentes)",
                            "mpi": "Índice de ocupação (100 = igual aos concorrentes)",
                            "categoria": "Categoria"},
                    color_discrete_sequence=[DESTAQUE, CLARO, VERDE, AREIA, TEXTO])
    g3.update_traces(textposition="top center", marker=dict(size=12))
    xs, ys = [100, q["ari"].min(), q["ari"].max()], [100, q["mpi"].min(), q["mpi"].max()]
    mx, my = max(max(xs) - min(xs), 1) * 0.12, max(max(ys) - min(ys), 1) * 0.12
    g3.update_xaxes(range=[min(xs) - mx, max(xs) + mx])      # garante que o 100 apareça
    g3.update_yaxes(range=[min(ys) - my, max(ys) + my])
    g3.add_vline(x=100, line_dash="dash", line_color=CLARO)
    g3.add_hline(y=100, line_dash="dash", line_color=CLARO)
    for texto, x, y, lado in [("Caro e cheio", .98, .97, "right"),
                              ("Caro e vazio", .98, .03, "right"),
                              ("Barato e cheio", .02, .97, "left"),
                              ("Barato e vazio", .02, .03, "left")]:
        g3.add_annotation(text=texto, xref="paper", yref="paper", x=x, y=y,
                          xanchor=lado, showarrow=False,
                          font=dict(color="#CDBFBB", size=12))
    g3.update_layout(height=520)
    mostrar(st, g3)
    st.caption("Como ler: as linhas tracejadas são 100 (igual ao grupo de concorrentes). "
               "À direita da linha vertical o hotel cobra mais que o grupo; acima da "
               "horizontal, vende mais quartos que o grupo. Conferência: preço × ocupação "
               f"÷ 100 difere do RGI em até {dec(q['conf'].max(), 1)} ponto(s).")

    st.subheader("Ranking (ordenado pelo RGI)")
    ranking = pd.DataFrame({
        "Posição": h.index + 1, "Hotel": h["hotel"], "Categoria": h["categoria"],
        "Ocupação (%)": h["ocupacao"] * 100, "Diária média": h["adr"],
        "Receita por quarto (RevPAR)": h["revpar"],
        "RGI (vs. concorrentes)": h["rgi"], "Avaliação": h["nota"].map(estrelas)})
    st.dataframe(ranking, hide_index=True,
                 column_config={
                     "Ocupação (%)": st.column_config.NumberColumn(format="%.1f%%"),
                     "Diária média": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                     "Receita por quarto (RevPAR)": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                     "RGI (vs. concorrentes)": st.column_config.NumberColumn(format="%.1f")})
    st.caption("Clique no título de uma coluna para ordenar. Avaliação: meia estrela "
               "mais próxima, com a nota exata ao lado.")
    baixar(st, ranking, "ranking_hoteis.csv", "Baixar ranking (CSV)")

    # --- Recomendações estratégicas (regra simples sobre ARI e MPI) ----
    st.subheader("Recomendações por hotel")
    rec = pd.DataFrame({"Hotel": h["hotel"],
                        "Índice de preço (ARI)": h["ari"],
                        "Índice de ocupação (MPI)": h["mpi"],
                        "Leitura": [recomendacao(x, y) for x, y in zip(h["ari"], h["mpi"])]})
    st.dataframe(rec, hide_index=True,
                 column_config={
                     "Índice de preço (ARI)": st.column_config.NumberColumn(format="%.1f"),
                     "Índice de ocupação (MPI)": st.column_config.NumberColumn(format="%.1f"),
                     "Leitura": st.column_config.TextColumn(width="large")})
    st.caption("Regra prática baseada no quadrante do mapa acima (preço e ocupação "
               "contra os concorrentes). É um ponto de partida para a conversa, não "
               "uma previsão: demanda, sazonalidade e eventos também pesam.")
    baixar(st, rec, "recomendacoes_hoteis.csv", "Baixar recomendações (CSV)")

    # --- Comparação direta entre dois hotéis ---------------------------
    st.subheader("Comparar dois hotéis")
    st.caption("Usa o ano e o período escolhidos à esquerda; o filtro de hotel não "
               "se aplica aqui, pois você escolhe os dois hotéis abaixo.")
    ca, cb = st.columns(2)
    hotel_a = ca.selectbox("Hotel A", todos_hoteis, index=0)
    hotel_b = cb.selectbox("Hotel B", todos_hoteis, index=min(1, len(todos_hoteis) - 1))
    base_cmp = diario[diario["year"].isin(ano_sel) & diario["date"].between(ini, fim)]
    if hotel_a == hotel_b:
        st.info("Escolha dois hotéis diferentes para comparar.")
    else:
        dois = por(base_cmp[base_cmp["hotel"].isin([hotel_a, hotel_b])], ["hotel"])
        if len(dois) < 2:
            st.info("Um dos hotéis não tem registros nesse período.")
        else:
            dois = dois.set_index("hotel")
            notas = a.groupby("hotel")["rating"].mean()
            cats = diario.drop_duplicates("hotel").set_index("hotel")["categoria"]

            def linha(nome, fn):
                return [nome] + [fn(x) for x in (hotel_a, hotel_b)]

            tabela = pd.DataFrame(
                [linha("Categoria", lambda x: cats[x]),
                 linha("Ocupação", lambda x: pct(dois.loc[x, "ocupacao"])),
                 linha("Diária média (ADR)", lambda x: moeda(dois.loc[x, "adr"])),
                 linha("RevPAR", lambda x: moeda(dois.loc[x, "revpar"])),
                 linha("Receita de hospedagem", lambda x: moeda_curta(dois.loc[x, "room_revenue"])),
                 linha("RGI (vs. concorrentes)", lambda x: dec(dois.loc[x, "rgi"], 1)),
                 linha("Índice de preço (ARI)", lambda x: dec(dois.loc[x, "ari"], 1)),
                 linha("Índice de ocupação (MPI)", lambda x: dec(dois.loc[x, "mpi"], 1)),
                 linha("Nota média", lambda x: estrelas(notas.get(x, float("nan"))))],
                columns=["Indicador", hotel_a, hotel_b])
            st.dataframe(tabela, hide_index=True)

            mm = por(base_cmp[base_cmp["hotel"].isin([hotel_a, hotel_b])], ["hotel", "month"])
            g_cmp = px.line(mm, x="month", y="revpar", color="hotel", markers=True,
                            title="RevPAR mês a mês: comparação dos dois hotéis<br>"
                                  f"<sup>{ini:%d/%m/%Y} a {fim:%d/%m/%Y}</sup>",
                            labels={"month": "", "revpar": "RevPAR", "hotel": "Hotel"},
                            color_discrete_sequence=[DESTAQUE, CLARO])
            g_cmp.update_xaxes(tickmode="array", tickvals=list(range(1, 13)), ticktext=MESES)
            g_cmp.update_yaxes(tickprefix=f"{MOEDA} ")
            mostrar(st, g_cmp)

elif secao == "Estratégias de preços":
    if p.empty:
        st.warning("Sem decisões de preço para esses filtros.")
        parar()

    var_media = p["realised_uplift_pct"].mean()
    positivas = (p["realised_uplift_pct"] > 0).mean()
    gap = p["rate_gap_pct"].mean()
    n_dec = inteiro(len(p))                        # 1442 -> "1.442"
    resumo(f"foram <b>{n_dec}</b> decisões semanais de preço. A variação realizada do "
           f"RevPAR foi positiva em <b>{pct(positivas)}</b> delas, com média de "
           f"<b>{dec(var_media)}%</b>. Em média, o preço cobrado ficou "
           f"<b>{dec(abs(gap), 1)}%</b> {'acima' if gap > 0 else 'abaixo'} da tarifa "
           f"de referência (MARS).")

    c = st.columns(3)
    c[0].metric("Decisões semanais", n_dec,
                help="Quantas vezes os hotéis decidiram manter, subir ou baixar o preço.")
    c[1].metric("Variação média do RevPAR", f"{dec(var_media)}%",
                help="Quanto o RevPAR variou, em média, depois de cada decisão.")
    c[2].metric("Preço vs. tarifa de referência", f"{dec(gap, 1)}%",
                help="Distância média entre o preço cobrado e o MARS. Positivo = acima.")

    st.info("**Atenção ao interpretar:** uma variação positiva do RevPAR depois de uma "
            "decisão de preço **não prova** que a decisão causou a melhora. Demanda, "
            "sazonalidade, eventos e o perfil de cada hotel também mudam os resultados.")

    semana = p.groupby("week_start", as_index=False)[["current_adr", "mars_rate"]].mean()
    semana = semana.rename(columns={"current_adr": "Preço cobrado",
                                    "mars_rate": "Tarifa de referência (MARS)"})
    g1 = px.line(semana.melt("week_start", var_name="Série", value_name="Tarifa"),
                 x="week_start", y="Tarifa", color="Série",
                 title=titulo("Preço cobrado x tarifa de referência (média semanal)", p),
                 color_discrete_sequence=[DESTAQUE, CLARO], labels={"week_start": ""})
    g1.update_yaxes(tickprefix=f"{MOEDA} ")
    col1, col2 = st.columns(2)
    mostrar(col1, g1)
    area_hist = col2.container()          # gráfico em cima, seletor embaixo
    area_sel = col2.container()
    modo_h = area_sel.radio("Ver distância do MARS", ["Todos juntos", "Por categoria"],
                            horizontal=True)
    if modo_h == "Todos juntos":
        g2 = px.histogram(p, x="rate_gap_pct", nbins=40,
                          title=titulo("Distância entre o preço cobrado e o MARS (%)", p),
                          color_discrete_sequence=[DESTAQUE],
                          labels={"rate_gap_pct": "Distância do MARS (%): positivo = acima"})
    else:
        # um quadro por categoria; histnorm="percent" deixa os quadros comparáveis
        g2 = px.histogram(p, x="rate_gap_pct", nbins=25, facet_col="categoria",
                          facet_col_wrap=3, histnorm="percent",
                          title=titulo("Distância do MARS (%), por categoria", p),
                          color_discrete_sequence=[DESTAQUE],
                          labels={"rate_gap_pct": "Distância do MARS (%)"})
        g2.for_each_annotation(lambda an: an.update(text=an.text.split("=")[-1]))
        area_sel.caption("Cada quadro é uma categoria e mostra, em %, quantas das suas "
                         "decisões ficaram em cada faixa de distância do MARS.")
    mostrar(area_hist, g2)

    # Nomes em português (valores novos, se existirem, ficam como estão)
    ACAO_PT = {"hold": "Manter o preço", "lower": "Reduzir o preço", "raise": "Aumentar o preço"}
    RESULTADO_PT = {"better": "Melhor", "in line": "Dentro do esperado", "worse": "Pior"}
    res = p.groupby(["action", "outcome"]).size().reset_index(name="Decisões")
    res["Ação"] = res["action"].map(ACAO_PT).fillna(res["action"])
    res["Resultado"] = res["outcome"].map(RESULTADO_PT).fillna(res["outcome"])
    # Cores com sentido: verde = melhor, areia = dentro do esperado, vermelho = pior
    g3 = px.bar(res, x="Ação", y="Decisões", color="Resultado", barmode="group",
                title=titulo("Resultado das decisões, por tipo de ação", p),
                category_orders={"Resultado": ["Melhor", "Dentro do esperado", "Pior"]},
                color_discrete_map={"Melhor": VERDE, "Dentro do esperado": AREIA,
                                    "Pior": DESTAQUE})

    h = por(d, ["hotel", "categoria"])
    h["Ocupação (%)"] = h["ocupacao"] * 100
    g4 = px.scatter(h, x="Ocupação (%)", y="adr", size="revpar",
                    color="categoria", hover_name="hotel",
                    title=f"Diária média x ocupação<br><sup>Tamanho da bolha = RevPAR · "
                          f"{escopo(d)} · {ini:%d/%m/%Y} a {fim:%d/%m/%Y}</sup>",
                    labels={"adr": "Diária média", "categoria": "Categoria"},
                    color_discrete_sequence=[DESTAQUE, CLARO, VERDE, AREIA, TEXTO])
    g4.update_yaxes(tickprefix=f"{MOEDA} ")
    col3, col4 = st.columns(2)
    mostrar(col3, g3)
    mostrar(col4, g4)

    st.subheader("Resultado de cada tipo de ação")
    resumo_acao = (p.groupby("action")
                   .agg(Decisoes=("action", "size"),
                        Variacao=("realised_uplift_pct", "mean"),
                        Melhor=("outcome", lambda s: (s == "better").mean() * 100),
                        Esperado=("outcome", lambda s: (s == "in line").mean() * 100),
                        Pior=("outcome", lambda s: (s == "worse").mean() * 100))
                   .reset_index())
    resumo_acao["action"] = resumo_acao["action"].map(ACAO_PT).fillna(resumo_acao["action"])
    resumo_acao = resumo_acao.rename(columns={
        "action": "Ação", "Decisoes": "Decisões", "Variacao": "Variação média do RevPAR (%)",
        "Melhor": "Resultado melhor (%)", "Esperado": "Dentro do esperado (%)",
        "Pior": "Resultado pior (%)"})
    st.dataframe(resumo_acao, hide_index=True,
                 column_config={
                     "Variação média do RevPAR (%)": st.column_config.NumberColumn(format="%.2f"),
                     "Resultado melhor (%)": st.column_config.NumberColumn(format="%.1f%%"),
                     "Dentro do esperado (%)": st.column_config.NumberColumn(format="%.1f%%"),
                     "Resultado pior (%)": st.column_config.NumberColumn(format="%.1f%%")})
    st.caption("Distância positiva do MARS = preço cobrado acima da tarifa de referência. "
               "“Resultado melhor (%)” é o percentual de decisões desse tipo que "
               "terminaram melhor que o esperado.")
    baixar(st, resumo_acao, "resultado_por_acao.csv", "Baixar esta tabela (CSV)")
    baixar(st, p.drop(columns=["year"], errors="ignore"), "decisoes_de_preco_filtradas.csv",
           "Baixar decisões filtradas (CSV)")

elif secao == "Avaliações dos hóspedes":
    if a.empty:
        st.warning("Sem avaliações para esses filtros.")
        parar()

    CRITERIOS = {"cleanliness": "Limpeza", "comfort": "Conforto",
                 "service_score": "Serviço", "location_score": "Localização",
                 "value_score": "Custo-benefício", "sleep_quality": "Sono"}

    por_h = (a.groupby(["hotel", "categoria"], as_index=False)
               .agg(n=("rating", "size"), nota=("rating", "mean"),
                    voltam=("would_return", "mean"))
               .sort_values("nota", ascending=False))
    melhor, pior = por_h.iloc[0], por_h.iloc[-1]
    texto_extra = ""
    if len(por_h) > 1:
        texto_extra = (f" O mais bem avaliado é <b>{esc(melhor['hotel'])}</b> "
                       f"({dec(melhor['nota'])}) e o que mais precisa melhorar é "
                       f"<b>{esc(pior['hotel'])}</b> ({dec(pior['nota'])}).")
    resumo(f"os hóspedes deram nota média <b>{dec(a['rating'].mean())}</b> (de 1 a 5), e "
           f"<b>{pct(a['would_return'].mean())}</b> disseram que voltariam." + texto_extra)

    c = st.columns(4)
    c[0].metric("Nota média", dec(a["rating"].mean()), help="Média das notas, de 1 a 5.")
    c[1].metric("Avaliações", inteiro(len(a)))
    c[2].metric("Positivas (notas 4 e 5)", pct((a["rating"] >= 4).mean()),
                help="Avaliações com 4 ou 5 estrelas.")
    c[3].metric("Notas 5", pct((a["rating"] == 5).mean()))
    c2 = st.columns(4)
    c2[0].metric("Negativas (notas 1 e 2)", pct((a["rating"] <= 2).mean()),
                 help="Avaliações com 1 ou 2 estrelas.")
    c2[1].metric("Voltariam", pct(a["would_return"].mean()),
                 help="Hóspedes que disseram que voltariam ao hotel.")
    c2[2].metric("Com resposta do hotel", pct(a["response_hours"].notna().mean()),
                 help="Avaliações que o hotel respondeu.")

    # --- Comentários em balões (como na referência) -------------
    st.subheader("O que os hóspedes escreveram")
    f1, f2, f3, f4 = st.columns(4)
    notas_sel = multi(f1, "Notas", [1, 2, 3, 4, 5], "Todas as notas")
    sent_sel = multi(f2, "Sentimento", sorted(a["sentiment"].dropna().unique()), "Todos")
    cen_sel = multi(f3, "Cenário", sorted(a["label"].dropna().unique()), "Todos")
    qtd = f4.selectbox("Quantidade", [6, 12, 24, 48], index=1)

    com = a[a["rating"].isin(notas_sel or [1, 2, 3, 4, 5])]
    if sent_sel:
        com = com[com["sentiment"].isin(sent_sel)]
    if cen_sel:
        com = com[com["label"].isin(cen_sel)]
    st.caption(f"{inteiro(len(com))} comentários encontrados; mostrando os {qtd} mais "
               "recentes. O nome em vermelho é o do hotel (os hóspedes são anônimos "
               "nos dados). Os comentários estão no idioma original (inglês).")

    vis = com.sort_values("stay_date", ascending=False).head(qtd)
    if vis.empty:
        st.info("Nenhum comentário com esses filtros.")
    else:
        cartoes = [cartao_avaliacao(r, i) for i, (_, r) in enumerate(vis.iterrows())]
        st.markdown('<div class="rev-painel" translate="no"><div class="rev-grid">'
                    + "".join(cartoes) + "</div></div>", unsafe_allow_html=True)

    tab_com = pd.DataFrame({
        "Estadia": vis["stay_date"].dt.strftime("%d/%m/%Y"),
        "Hotel": vis["hotel"], "Nota": vis["rating"], "Título": vis["title"],
        "Comentário": vis["text"], "Cenário": vis["label"]})
    with st.expander("Ver os comentários em tabela"):
        st.dataframe(tab_com, hide_index=True,
                     column_config={"Comentário": st.column_config.TextColumn(width="large")})
        baixar(st, tab_com, "comentarios_filtrados.csv", "Baixar comentários (CSV)")

    # --- Estrelas por hotel --------------------------------------
    st.subheader("Estrelas por hotel")
    st.dataframe(pd.DataFrame({
        "Hotel": por_h["hotel"], "Categoria": por_h["categoria"],
        "Avaliações": por_h["n"], "Avaliação": por_h["nota"].map(estrelas),
        "Voltariam (%)": por_h["voltam"] * 100}), hide_index=True,
        column_config={"Voltariam (%)": st.column_config.NumberColumn(format="%.1f%%")})
    st.caption("Estrelas: escala de 0 a 5, arredondada para a meia estrela mais "
               "próxima (4,8 vira 5; 4,3 vira 4 e meia). A nota exata aparece ao lado.")

    # --- Gráficos de satisfação ----------------------------------
    # Como cada hotel foi avaliado: % de notas 1 a 5, em barras empilhadas
    cont = (a.groupby(["hotel", "rating"]).size().unstack(fill_value=0)
              .reindex(columns=[1, 2, 3, 4, 5], fill_value=0))
    pct_h = cont.div(cont.sum(axis=1), axis=0) * 100
    pct_h = pct_h.loc[por_h.sort_values("nota")["hotel"]]     # melhor no topo
    longo = pct_h.reset_index().melt(id_vars="hotel", var_name="Nota",
                                     value_name="Percentual")
    longo["Nota"] = longo["Nota"].astype(str)
    g1 = px.bar(longo, x="Percentual", y="hotel", color="Nota", orientation="h",
                title=titulo("Como cada hotel foi avaliado (% de notas de 1 a 5)", a),
                labels={"hotel": "", "Percentual": "% das avaliações"},
                category_orders={"Nota": ["1", "2", "3", "4", "5"]},
                color_discrete_map={"1": "#C8444A", "2": "#E89A8A", "3": AREIA,
                                    "4": "#9CCDB3", "5": VERDE})
    g1.update_xaxes(range=[0, 100], ticksuffix="%")

    mot = a.groupby(["label", "sentiment"]).size().reset_index(name="Avaliações")
    g2 = px.bar(mot, x="Avaliações", y="label", color="sentiment", orientation="h",
                title=titulo("Do que os hóspedes falam, por sentimento", a),
                labels={"label": "", "sentiment": "Sentimento"},
                color_discrete_map={"Positivo": VERDE, "Negativo": DESTAQUE,
                                    "Misto": AREIA, "Neutro": AREIA})
    col1, col2 = st.columns(2)
    mostrar(col1, g1)
    mostrar(col2, g2)

    crit = a.groupby("hotel")[list(CRITERIOS)].mean().rename(columns=CRITERIOS)
    g3 = px.imshow(crit, text_auto=".1f", aspect="auto", zmin=1, zmax=5,
                   title=titulo("Nota de cada critério, por hotel (1 a 5)", a),
                   color_continuous_scale=[BORDA, VERDE])

    a = a.assign(mes=a["stay_date"].dt.to_period("M").dt.to_timestamp())
    mes = a.groupby(["mes", "categoria"], as_index=False)["rating"].mean()
    g4 = px.line(mes, x="mes", y="rating", color="categoria",
                 title=titulo("Nota média mês a mês, por categoria", a),
                 labels={"mes": "", "rating": "Nota média", "categoria": "Categoria"},
                 color_discrete_sequence=[DESTAQUE, CLARO, VERDE, AREIA, TEXTO])
    col3, col4 = st.columns(2)
    mostrar(col3, g3)
    mostrar(col4, g4)

    # --- Fluxo das avaliações (Sankey): do cenário até a nota -----
    fluxo = a.groupby(["label", "rating"]).size().reset_index(name="n")
    cenarios = list(fluxo.groupby("label")["n"].sum().sort_values(ascending=False).index)
    cores_nota = ["#C8444A", "#E89A8A", AREIA, "#9CCDB3", VERDE]
    posicao = {c: i for i, c in enumerate(cenarios)}
    g7 = go.Figure(go.Sankey(
        arrangement="snap",
        node=dict(label=cenarios + [f"Nota {i}" for i in range(1, 6)], pad=14,
                  thickness=16, color=[CLARO] * len(cenarios) + cores_nota),
        link=dict(source=[posicao[c] for c in fluxo["label"]],
                  target=[len(cenarios) + int(r) - 1 for r in fluxo["rating"]],
                  value=fluxo["n"].tolist(),
                  color=[rgba(cores_nota[int(r) - 1], 0.45) for r in fluxo["rating"]])))
    g7.update_layout(title=titulo("Fluxo das avaliações: do motivo (cenário) até a nota", a),
                     height=520)
    mostrar(st, g7)
    st.caption("Cada faixa liga um motivo (cenário) à nota que os hóspedes deram. "
               "Quanto mais larga a faixa, mais avaliações.")

    # --- Nuvens de palavras: positivas x negativas ----------------
    st.subheader("O que os hóspedes mais dizem")
    pos = " ".join(a.loc[a["rating"] >= 4, "text"].dropna())
    neg = " ".join(a.loc[a["rating"] <= 2, "text"].dropna())
    nc1, nc2 = st.columns(2)
    for alvo, txt, tom, rotulo in [(nc1, pos, "pos", "avaliações positivas (notas 4 e 5)"),
                                   (nc2, neg, "neg", "avaliações negativas (notas 1 e 2)")]:
        alvo.markdown(f"**Palavras mais usadas nas {rotulo}**")
        if not txt.strip():
            alvo.info("Sem avaliações desse tipo nos filtros atuais.")
        elif TEM_NUVEM:
            alvo.image(gerar_nuvem(txt, tom))
        else:
            top = palavras_frequentes(txt)
            gb = px.bar(top, x="Menções", y="Palavra", orientation="h",
                        color_discrete_sequence=[VERDE if tom == "pos" else DESTAQUE])
            gb.update_yaxes(autorange="reversed", title="")
            mostrar(alvo, gb)
    st.caption("Os comentários do dataset estão em inglês, por isso as palavras também "
               "aparecem em inglês. Palavras comuns e termos genéricos de hotel "
               "(hotel, room, stay...) foram removidos."
               + ("" if TEM_NUVEM else " Para ver nuvens de palavras em vez de barras, "
                  "instale a biblioteca: python -m pip install wordcloud"))

    # --- Avaliações x resultados financeiros ---------------------
    h = por(d, ["hotel", "categoria"])
    h["nota"] = h["hotel"].map(a.groupby("hotel")["rating"].mean())
    g5 = px.scatter(h, x="nota", y="revpar", color="categoria", hover_name="hotel",
                    title=titulo("Hotéis mais bem avaliados rendem mais? (nota x RevPAR)", a),
                    labels={"nota": "Nota média", "revpar": "RevPAR",
                            "categoria": "Categoria"},
                    color_discrete_sequence=[DESTAQUE, CLARO, VERDE, AREIA, TEXTO])
    g5.update_yaxes(tickprefix=f"{MOEDA} ")
    if "segment" in a.columns:
        seg = a.groupby("segment", as_index=False).agg(nota=("rating", "mean"))
        g6 = px.bar(seg, x="segment", y="nota",
                    title=titulo("Nota média por tipo de hóspede", a),
                    labels={"segment": "", "nota": "Nota média"},
                    color_discrete_sequence=[CLARO])
        g6.update_yaxes(range=[1, 5])
    col5, col6 = st.columns(2)
    mostrar(col5, g5)
    if "segment" in a.columns:
        mostrar(col6, g6)
    if h["nota"].notna().sum() >= 3:
        st.caption(f"Correlação (Pearson) entre nota e RevPAR: {dec(h['nota'].corr(h['revpar']))} "
                   f"({h['nota'].notna().sum()} hotéis). Vai de -1 a 1; perto de 0 = sem "
                   "relação clara. Correlação não prova causa: categoria, preço e "
                   "localização podem influenciar a nota e o RevPAR ao mesmo tempo.")

elif secao == "Eventos e projeções":
    # ---------------------------------------------------------------
    # 5.1 Eventos: dias comuns x dias de evento
    # ---------------------------------------------------------------
    st.subheader("Dias comuns x dias de eventos")
    cols_ev = [c for c in diario.columns if "event" in c.lower()]
    if not cols_ev:
        st.info("Não encontrei, na tabela daily_market, nenhuma coluna com "
                "“event” no nome. Veja abaixo as colunas disponíveis e confira no "
                "README do dataset onde os eventos aparecem (talvez em outro arquivo).")
        with st.expander("Colunas disponíveis na tabela daily_market"):
            st.write(list(diario.columns))
    else:
        col_ev = st.selectbox("Coluna que indica evento", cols_ev,
                              help="Se houver mais de uma, escolha a que marca os dias "
                                   "com evento na cidade.")
        s = d[col_ev]
        if pd.api.types.is_bool_dtype(s):
            flag = s
        elif pd.api.types.is_numeric_dtype(s):
            flag = s.fillna(0) > 0
        else:
            flag = s.notna() & ~s.astype(str).str.strip().str.lower().isin(
                ["", "none", "no", "false", "0", "nan", "null"])
        de = d.assign(evento=flag.map({True: "Dias de evento", False: "Dias comuns"}))
        if de["evento"].nunique() < 2:
            st.info("Com os filtros atuais só existe um tipo de dia (comum ou de "
                    "evento). Amplie o período, o ano ou os hotéis, ou escolha outra coluna.")
        else:
            ev = por(de, ["evento"]).set_index("evento")
            registros = de.groupby("evento").size()
            rec_media = de.groupby("evento")["room_revenue"].mean()
            ganho = ev.loc["Dias de evento", "revpar"] / ev.loc["Dias comuns", "revpar"] - 1
            resumo(f"nos dias de evento o RevPAR foi <b>{dec(abs(ganho) * 100, 1)}%</b> "
                   f"{'maior' if ganho >= 0 else 'menor'} que nos dias comuns, com ocupação de "
                   f"<b>{pct(ev.loc['Dias de evento', 'ocupacao'])}</b> contra "
                   f"<b>{pct(ev.loc['Dias comuns', 'ocupacao'])}</b>.")
            tab_ev = pd.DataFrame({
                "Tipo de dia": ev.index, "Registros (hotel-dia)": registros.reindex(ev.index).values,
                "Ocupação (%)": ev["ocupacao"].values * 100, "Diária média (ADR)": ev["adr"].values,
                "RevPAR": ev["revpar"].values,
                "Receita média por hotel-dia": rec_media.reindex(ev.index).values})
            st.dataframe(tab_ev, hide_index=True,
                         column_config={
                             "Registros (hotel-dia)": st.column_config.NumberColumn(format="%d"),
                             "Ocupação (%)": st.column_config.NumberColumn(format="%.1f%%"),
                             "Diária média (ADR)": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                             "RevPAR": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                             "Receita média por hotel-dia": st.column_config.NumberColumn(format=f"{MOEDA} %.0f")})
            cor_ev = {"Dias comuns": CLARO, "Dias de evento": DESTAQUE}
            ge1 = px.bar(tab_ev, x="Tipo de dia", y="Ocupação (%)", color="Tipo de dia",
                         color_discrete_map=cor_ev,
                         title=titulo("Ocupação: dias comuns x dias de evento", d))
            ge2 = px.bar(tab_ev, x="Tipo de dia", y="RevPAR", color="Tipo de dia",
                         color_discrete_map=cor_ev,
                         title=titulo("RevPAR: dias comuns x dias de evento", d))
            ge2.update_yaxes(tickprefix=f"{MOEDA} ")
            for g in (ge1, ge2):
                g.update_layout(showlegend=False)
                g.update_xaxes(title="")
            colx, coly = st.columns(2)
            mostrar(colx, ge1)
            mostrar(coly, ge2)
            st.caption(f"Coluna usada para marcar os eventos: “{col_ev}”. Eventos "
                       "costumam cair em épocas de alta procura, então parte da "
                       "diferença pode vir da sazonalidade, e não só do evento. "
                       "É uma associação, não prova de causa.")
            baixar(st, tab_ev, "eventos_vs_dias_comuns.csv")

    # ---------------------------------------------------------------
    # 5.2 Projeção: três cenários com hipóteses explícitas
    # ---------------------------------------------------------------
    ult = anos[-1]
    prox = ult + 1
    st.subheader(f"Projeção para {prox}: três cenários")
    base = diario[diario["hotel"].isin(hotel_sel or todos_hoteis)
                  & diario["categoria"].isin(cat_sel or todas_cats)]
    st.caption("A projeção usa os hotéis e categorias escolhidos, mas ignora os filtros "
               "de ano e período: ela parte sempre do último ano completo dos dados.")
    anual = por(base, ["year"]).set_index("year")
    mm = (por(base[base["year"] == ult], ["month"]).set_index("month")
          .reindex(range(1, 13)))
    mm = mm.dropna(subset=["rooms_available", "ocupacao", "adr"])
    if mm.empty:
        st.info("Não há dados suficientes para projetar com esses filtros.")
    else:
        if len(anos) > 1 and (ult - 1) in anual.index:
            g_hist = anual.loc[ult, "adr"] / anual.loc[ult - 1, "adr"] - 1
            texto_hist = (f"De {ult - 1} para {ult}, a diária média variou "
                          f"{dec(g_hist * 100, 1)}%.")
        else:
            g_hist, texto_hist = 0.0, "Só há um ano de dados; o ponto de partida é 0%."
        adr_mod = float(max(-10.0, min(10.0, round(g_hist * 100, 1))))
        st.markdown(f"**Hipóteses (você pode mudar).** {texto_hist} Cada cenário "
                    "aplica uma variação na diária média e na ocupação sobre os meses "
                    f"de {ult}; a quantidade de quartos disponíveis fica igual.")
        padrao = {"Otimista": (adr_mod + 3.0, 2.0), "Moderado": (adr_mod, 0.0),
                  "Pessimista": (adr_mod - 3.0, -3.0)}
        cores_cen = {"Otimista": VERDE, "Moderado": AREIA, "Pessimista": DESTAQUE}
        hip = {}
        cols_h = st.columns(3)
        for col_h, (nome, (g_adr, g_occ)) in zip(cols_h, padrao.items()):
            col_h.markdown(f"**{nome}**")
            hip[nome] = (
                col_h.number_input("Variação da diária média (%)", value=float(g_adr),
                                   step=0.5, key=f"adr_{nome}"),
                col_h.number_input("Variação da ocupação (pontos percentuais)",
                                   value=float(g_occ), step=0.5, key=f"occ_{nome}"))

        linhas, mensal_cen = [], []
        rec_base = mm["room_revenue"].sum()
        for nome, (g_adr, g_occ) in hip.items():
            occ = (mm["ocupacao"] + g_occ / 100).clip(lower=0.0, upper=0.98)
            adr = mm["adr"] * (1 + g_adr / 100)
            vendidos = mm["rooms_available"] * occ
            receita = vendidos * adr
            for mes_i in mm.index:
                mensal_cen.append({"month": mes_i, "Cenário": nome,
                                   "Receita": receita.loc[mes_i]})
            linhas.append({
                "Cenário": nome, "Variação da diária (%)": g_adr,
                "Variação da ocupação (pp)": g_occ,
                "Ocupação (%)": vendidos.sum() / mm["rooms_available"].sum() * 100,
                "Diária média": receita.sum() / vendidos.sum(),
                "RevPAR": receita.sum() / mm["rooms_available"].sum(),
                "Receita de hospedagem": receita.sum(),
                f"Receita vs. {ult} (%)": (receita.sum() / rec_base - 1) * 100})
        tab_proj = pd.DataFrame(linhas)
        for mes_i in mm.index:
            mensal_cen.append({"month": mes_i, "Cenário": f"Real {ult}",
                               "Receita": mm.loc[mes_i, "room_revenue"]})
        mensal_cen = pd.DataFrame(mensal_cen)

        otimo = tab_proj.set_index("Cenário")
        resumo(f"em {prox}, a receita de hospedagem ficaria entre "
               f"<b>{esc(moeda_curta(otimo.loc['Pessimista', 'Receita de hospedagem']))}</b> "
               f"(pessimista) e <b>{esc(moeda_curta(otimo.loc['Otimista', 'Receita de hospedagem']))}</b> "
               f"(otimista), contra <b>{esc(moeda_curta(rec_base))}</b> em {ult}. "
               "São estimativas condicionais às hipóteses acima, não previsões.")

        st.dataframe(tab_proj, hide_index=True,
                     column_config={
                         "Variação da diária (%)": st.column_config.NumberColumn(format="%.1f%%"),
                         "Variação da ocupação (pp)": st.column_config.NumberColumn(format="%.1f"),
                         "Ocupação (%)": st.column_config.NumberColumn(format="%.1f%%"),
                         "Diária média": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                         "RevPAR": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                         "Receita de hospedagem": st.column_config.NumberColumn(format=f"{MOEDA} %.0f"),
                         f"Receita vs. {ult} (%)": st.column_config.NumberColumn(format="%.1f%%")})

        gp = px.line(mensal_cen, x="month", y="Receita", color="Cenário", markers=True,
                     title=f"Receita de hospedagem por mês: real {ult} e cenários {prox}<br>"
                           f"<sup>{escopo(base)}</sup>",
                     color_discrete_map={**cores_cen, f"Real {ult}": TEXTO},
                     labels={"month": ""})
        gp.update_xaxes(tickmode="array", tickvals=list(range(1, 13)), ticktext=MESES)
        gp.update_yaxes(tickprefix=f"{MOEDA} ")
        mostrar(st, gp)
        st.caption(f"Método: para cada mês de {ult}, somamos à ocupação a variação em "
                   "pontos percentuais (limitada a 0%–98%) e aplicamos a variação "
                   "percentual na diária média; a receita é quartos disponíveis × "
                   "ocupação × diária. Os dados cobrem poucos anos e são sintéticos, "
                   "então a projeção serve para pensar em cenários, e não para decidir "
                   "sozinha. Eventos futuros e mudanças de mercado não estão incluídos.")
        baixar(st, tab_proj, f"projecao_{prox}.csv", "Baixar projeção (CSV)")


rodape()
