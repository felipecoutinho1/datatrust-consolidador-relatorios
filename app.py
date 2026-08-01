"""Interface web do consolidador e validador de relatórios."""

from __future__ import annotations

from pathlib import Path
import tempfile

import pandas as pd
import streamlit as st

from src.config import PASTA_DADOS_EXEMPLO
from src.leitura import arquivos_carregados, listar_arquivos
from src.pipeline import ResultadoPipeline, processar_arquivos
from src.relatorio import exportar_excel


st.set_page_config(
    page_title="DataTrust | Validação de relatórios",
    page_icon="✓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .stApp { background: #f5f7fb; }
      [data-testid="stSidebar"] { background: #10233f; }
      [data-testid="stSidebar"] * { color: #f8fafc; }
      .hero {
        padding: 2.2rem 2.4rem; border-radius: 20px;
        background: linear-gradient(120deg, #10233f 0%, #1c4d78 62%, #168f8b 100%);
        color: white; margin-bottom: 1.4rem; box-shadow: 0 12px 30px rgba(16,35,63,.14);
      }
      .hero h1 { margin: 0 0 .45rem 0; font-size: 2.35rem; color: white; }
      .hero p { margin: 0; max-width: 820px; color: #dbeafe; font-size: 1.04rem; }
      .eyebrow { text-transform: uppercase; letter-spacing: .12em; font-size: .75rem; font-weight: 700; color: #81e6d9; }
      [data-testid="stMetric"] {
        background: white; padding: 1rem 1.1rem; border-radius: 14px;
        border: 1px solid #e5eaf2; box-shadow: 0 5px 16px rgba(15,23,42,.05);
      }
      [data-testid="stMetricValue"] { font-size: 1.65rem; }
      .step-card { background: white; padding: 1rem 1.1rem; border: 1px solid #e5eaf2; border-radius: 14px; min-height: 120px; }
      .step-number { display:inline-block; background:#dff7f4; color:#0f766e; padding:.2rem .55rem; border-radius:999px; font-weight:700; }
      .quality-good { color: #047857; font-weight: 700; }
      div[data-testid="stFileUploader"] { background: white; padding: 1rem; border-radius: 14px; border: 1px solid #e5eaf2; }
      .footer { color:#64748b; font-size:.85rem; margin-top:2rem; border-top:1px solid #dde3ec; padding-top:1rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


def moeda(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def gerar_download(resultado: ResultadoPipeline) -> bytes:
    with tempfile.TemporaryDirectory() as pasta:
        caminho = exportar_excel(resultado, Path(pasta) / "relatorio_consolidado.xlsx")
        return caminho.read_bytes()


def mostrar_resultado(resultado: ResultadoPipeline) -> None:
    st.markdown("### Visão executiva")
    colunas = st.columns(5)
    colunas[0].metric("Arquivos", resultado.indicadores["arquivos_processados"])
    colunas[1].metric("Registros válidos", resultado.indicadores["registros_validos"])
    colunas[2].metric("Rejeitados", resultado.indicadores["registros_rejeitados"])
    colunas[3].metric("Qualidade", f"{resultado.indicadores['taxa_qualidade']:.1%}")
    faturamento_mil = resultado.indicadores["faturamento_total"] / 1_000
    colunas[4].metric("Faturamento", f"R$ {faturamento_mil:.1f}k".replace(".", ","), help=moeda(resultado.indicadores["faturamento_total"]))

    qualidade = resultado.indicadores["taxa_qualidade"]
    if qualidade >= 0.9:
        st.success("Qualidade alta: pelo menos 90% dos registros passaram pelas regras.")
    elif qualidade >= 0.7:
        st.warning("Qualidade moderada: revise os registros rejeitados antes de usar a base.")
    else:
        st.error("Qualidade baixa: a base exige correções antes da análise.")

    painel, qualidade_tab, auditoria, dados = st.tabs(
        ["Painel", "Qualidade dos dados", "Auditoria", "Dados consolidados"]
    )
    with painel:
        esquerda, direita = st.columns([1.15, 1])
        with esquerda:
            st.markdown("#### Faturamento mensal")
            mensal = resultado.por_periodo.set_index("periodo")["faturamento"]
            st.bar_chart(mensal, color="#168f8b", height=330)
        with direita:
            st.markdown("#### Produtos por faturamento")
            produtos = resultado.por_produto.head(8).set_index("produto")["faturamento"]
            st.bar_chart(produtos, horizontal=True, color="#2f6da1", height=330)
    with qualidade_tab:
        st.markdown("#### Registros rejeitados e motivo")
        st.caption("Cada linha mantém o arquivo e o número da linha original para facilitar a correção.")
        st.dataframe(resultado.erros, use_container_width=True, hide_index=True)
        st.markdown("#### Vendas sinalizadas como anomalias")
        st.dataframe(resultado.anomalias, use_container_width=True, hide_index=True)
    with auditoria:
        st.markdown("#### Log por arquivo")
        st.dataframe(resultado.log, use_container_width=True, hide_index=True)
        st.info("O log mostra quais arquivos foram lidos e quantas linhas foram aceitas ou rejeitadas.")
    with dados:
        st.markdown("#### Base pronta para análise")
        st.dataframe(resultado.consolidado, use_container_width=True, hide_index=True)

    st.download_button(
        "Baixar relatório auditável",
        gerar_download(resultado),
        "relatorio_consolidado.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        type="primary",
        use_container_width=True,
    )


with st.sidebar:
    st.markdown("## DataTrust")
    st.caption("Consolidação e qualidade de dados")
    st.markdown("---")
    st.markdown("**O sistema verifica**")
    st.markdown("✓ Cabeçalhos diferentes  \n✓ Datas e moedas  \n✓ Campos obrigatórios  \n✓ Duplicidades  \n✓ Valores fora do padrão")
    st.markdown("---")
    st.caption("Projeto demonstrativo desenvolvido em Python, pandas e Streamlit.")

st.markdown(
    """
    <section class="hero">
      <div class="eyebrow">Automação de qualidade de dados</div>
      <h1>Consolidador e validador de relatórios</h1>
      <p>Transforme arquivos CSV e Excel inconsistentes em uma base única, validada e rastreável — pronta para análise e auditoria.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

passos = st.columns(3)
passos[0].markdown('<div class="step-card"><span class="step-number">1</span><h4>Envie os relatórios</h4><p>Selecione vários arquivos CSV ou Excel, mesmo com cabeçalhos diferentes.</p></div>', unsafe_allow_html=True)
passos[1].markdown('<div class="step-card"><span class="step-number">2</span><h4>Valide automaticamente</h4><p>O sistema padroniza os dados e separa erros com justificativa.</p></div>', unsafe_allow_html=True)
passos[2].markdown('<div class="step-card"><span class="step-number">3</span><h4>Baixe o resultado</h4><p>Receba um Excel auditável com indicadores, dados válidos e rejeições.</p></div>', unsafe_allow_html=True)

st.markdown("### Começar processamento")
origem_upload, origem_demo = st.columns([2.2, 1])
with origem_upload:
    uploads = st.file_uploader(
        "Arquivos de vendas",
        type=["csv", "xlsx", "xls"],
        accept_multiple_files=True,
        help="Os arquivos devem conter data, produto, quantidade, preço, vendedor e região, ainda que os nomes das colunas sejam diferentes.",
    )
with origem_demo:
    st.markdown("**Ainda não tem arquivos?**")
    st.caption("Use os três relatórios inconsistentes incluídos no projeto.")
    usar_demo = st.button("Carregar demonstração", use_container_width=True)

if uploads:
    if st.button("Processar arquivos enviados", type="primary", use_container_width=True):
        try:
            st.session_state["resultado"] = processar_arquivos(arquivos_carregados(uploads))
        except ValueError as erro:
            st.error(str(erro))
elif usar_demo:
    st.session_state["resultado"] = processar_arquivos(listar_arquivos(PASTA_DADOS_EXEMPLO))

if "resultado" in st.session_state:
    st.markdown("---")
    mostrar_resultado(st.session_state["resultado"])

st.markdown('<div class="footer">Dados processados localmente durante a sessão. Nenhum arquivo é armazenado pela aplicação.</div>', unsafe_allow_html=True)
