"""Multilingual web interface for the report consolidator and validator."""

from __future__ import annotations

from pathlib import Path
import tempfile

import streamlit as st

from src.config import PASTA_DADOS_EXEMPLO
from src.i18n import t, translate_dataframe
from src.leitura import arquivos_carregados, listar_arquivos
from src.pipeline import ResultadoPipeline, processar_arquivos
from src.relatorio import exportar_excel


st.set_page_config(
    page_title="DataTrust",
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
      div[data-testid="stFileUploader"] { background: white; padding: 1rem; border-radius: 14px; border: 1px solid #e5eaf2; }
      .language-label { color:#64748b; font-size:.78rem; text-align:right; margin:.1rem 0 .25rem; }
      div[data-testid="stHorizontalBlock"]:has(.language-label) { gap:.35rem; }
      .footer { color:#64748b; font-size:.85rem; margin-top:2rem; border-top:1px solid #dde3ec; padding-top:1rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


if "language" not in st.session_state:
    st.session_state["language"] = "pt"

language = st.session_state["language"]


def selecionar_idioma(novo_idioma: str) -> None:
    st.session_state["language"] = novo_idioma
    st.rerun()


espaco, pt_col, en_col, es_col = st.columns([12, 1, 1, 1], vertical_alignment="bottom")
with espaco:
    st.markdown('<div class="language-label">Idioma · Language</div>', unsafe_allow_html=True)
with pt_col:
    if st.button("🇧🇷", help="Português", type="primary" if language == "pt" else "secondary", key="lang_pt"):
        selecionar_idioma("pt")
with en_col:
    if st.button("🇺🇸", help="English", type="primary" if language == "en" else "secondary", key="lang_en"):
        selecionar_idioma("en")
with es_col:
    if st.button("🇪🇸", help="Español", type="primary" if language == "es" else "secondary", key="lang_es"):
        selecionar_idioma("es")


def moeda(valor: float) -> str:
    if language == "en":
        return f"R$ {valor:,.2f}"
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def gerar_download(resultado: ResultadoPipeline) -> bytes:
    with tempfile.TemporaryDirectory() as pasta:
        caminho = exportar_excel(
            resultado,
            Path(pasta) / "relatorio_consolidado.xlsx",
            language=language,
        )
        return caminho.read_bytes()


def mostrar_resultado(resultado: ResultadoPipeline) -> None:
    st.markdown(f"### {t(language, 'executive')}")
    colunas = st.columns(5)
    colunas[0].metric(t(language, "files"), resultado.indicadores["arquivos_processados"])
    colunas[1].metric(t(language, "valid_records"), resultado.indicadores["registros_validos"])
    colunas[2].metric(t(language, "rejected"), resultado.indicadores["registros_rejeitados"])
    colunas[3].metric(t(language, "quality"), f"{resultado.indicadores['taxa_qualidade']:.1%}")
    faturamento_mil = resultado.indicadores["faturamento_total"] / 1_000
    suffix = "k"
    compact_value = f"R$ {faturamento_mil:.1f}{suffix}"
    if language != "en":
        compact_value = compact_value.replace(".", ",")
    colunas[4].metric(
        t(language, "revenue"),
        compact_value,
        help=moeda(resultado.indicadores["faturamento_total"]),
    )

    qualidade = resultado.indicadores["taxa_qualidade"]
    if qualidade >= 0.9:
        st.success(t(language, "quality_high"))
    elif qualidade >= 0.7:
        st.warning(t(language, "quality_medium"))
    else:
        st.error(t(language, "quality_low"))

    painel, qualidade_tab, auditoria, dados = st.tabs(
        [
            t(language, "dashboard"),
            t(language, "data_quality"),
            t(language, "audit"),
            t(language, "consolidated_data"),
        ]
    )
    with painel:
        esquerda, direita = st.columns([1.15, 1])
        with esquerda:
            st.markdown(f"#### {t(language, 'monthly_revenue')}")
            mensal = resultado.por_periodo.set_index("periodo")["faturamento"]
            st.bar_chart(mensal, color="#168f8b", height=330)
        with direita:
            st.markdown(f"#### {t(language, 'products_revenue')}")
            produtos = resultado.por_produto.head(8).set_index("produto")["faturamento"]
            st.bar_chart(produtos, horizontal=True, color="#2f6da1", height=330)
    with qualidade_tab:
        st.markdown(f"#### {t(language, 'rejected_title')}")
        st.caption(t(language, "rejected_caption"))
        st.dataframe(
            translate_dataframe(resultado.erros, language),
            width="stretch",
            hide_index=True,
        )
        st.markdown(f"#### {t(language, 'anomalies')}")
        st.dataframe(
            translate_dataframe(resultado.anomalias, language),
            width="stretch",
            hide_index=True,
        )
    with auditoria:
        st.markdown(f"#### {t(language, 'log')}")
        st.dataframe(
            translate_dataframe(resultado.log, language),
            width="stretch",
            hide_index=True,
        )
        st.info(t(language, "log_info"))
    with dados:
        st.markdown(f"#### {t(language, 'ready_data')}")
        st.dataframe(
            translate_dataframe(resultado.consolidado, language),
            width="stretch",
            hide_index=True,
        )

    file_names = {
        "pt": "relatorio_consolidado.xlsx",
        "en": "consolidated_report.xlsx",
        "es": "informe_consolidado.xlsx",
    }
    st.download_button(
        t(language, "download"),
        gerar_download(resultado),
        file_names[language],
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        type="primary",
        width="stretch",
    )


with st.sidebar:
    st.markdown("## DataTrust")
    st.caption(t(language, "sidebar_subtitle"))
    st.markdown("---")
    st.markdown(f"**{t(language, 'system_checks')}**")
    checks = ["check_headers", "check_dates", "check_required", "check_duplicates", "check_outliers"]
    st.markdown("  \n".join(f"✓ {t(language, key)}" for key in checks))
    st.markdown("---")
    st.caption(t(language, "built_with"))

st.markdown(
    f"""
    <section class="hero">
      <div class="eyebrow">{t(language, 'eyebrow')}</div>
      <h1>{t(language, 'hero_title')}</h1>
      <p>{t(language, 'hero_text')}</p>
    </section>
    """,
    unsafe_allow_html=True,
)

passos = st.columns(3)
for position, column in enumerate(passos, start=1):
    column.markdown(
        f'<div class="step-card"><span class="step-number">{position}</span>'
        f'<h4>{t(language, f"step{position}_title")}</h4>'
        f'<p>{t(language, f"step{position}_text")}</p></div>',
        unsafe_allow_html=True,
    )

st.markdown(f"### {t(language, 'start')}")
origem_upload, origem_demo = st.columns([2.2, 1])
with origem_upload:
    uploads = st.file_uploader(
        t(language, "sales_files"),
        type=["csv", "xlsx", "xls"],
        accept_multiple_files=True,
        help=t(language, "upload_help"),
    )
with origem_demo:
    st.markdown(f"**{t(language, 'no_files')}**")
    st.caption(t(language, "demo_caption"))
    usar_demo = st.button(t(language, "load_demo"), width="stretch")

if uploads:
    if st.button(t(language, "process_files"), type="primary", width="stretch"):
        try:
            st.session_state["resultado"] = processar_arquivos(arquivos_carregados(uploads))
        except ValueError as erro:
            st.error(f"{t(language, 'processing_error')}: {erro}")
elif usar_demo:
    st.session_state["resultado"] = processar_arquivos(listar_arquivos(PASTA_DADOS_EXEMPLO))

if "resultado" in st.session_state:
    st.markdown("---")
    mostrar_resultado(st.session_state["resultado"])

st.markdown(
    f'<div class="footer">{t(language, "footer")}</div>',
    unsafe_allow_html=True,
)
