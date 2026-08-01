"""Traduções da interface e dos relatórios exportados."""

from __future__ import annotations

import pandas as pd


LANGUAGES = {
    "Português": "pt",
    "English": "en",
    "Español": "es",
}


TEXTS = {
    "pt": {
        "page_title": "DataTrust | Validação de relatórios",
        "language": "Idioma / Language / Idioma",
        "sidebar_subtitle": "Consolidação e qualidade de dados",
        "system_checks": "O sistema verifica",
        "check_headers": "Cabeçalhos diferentes",
        "check_dates": "Datas e moedas",
        "check_required": "Campos obrigatórios",
        "check_duplicates": "Duplicidades",
        "check_outliers": "Valores fora do padrão",
        "built_with": "Projeto demonstrativo desenvolvido em Python, pandas e Streamlit.",
        "eyebrow": "Automação de qualidade de dados",
        "hero_title": "Consolidador e validador de relatórios",
        "hero_text": "Transforme arquivos CSV e Excel inconsistentes em uma base única, validada e rastreável — pronta para análise e auditoria.",
        "step1_title": "Envie os relatórios",
        "step1_text": "Selecione vários arquivos CSV ou Excel, mesmo com cabeçalhos diferentes.",
        "step2_title": "Valide automaticamente",
        "step2_text": "O sistema padroniza os dados e separa erros com justificativa.",
        "step3_title": "Baixe o resultado",
        "step3_text": "Receba um Excel auditável com indicadores, dados válidos e rejeições.",
        "start": "Começar processamento",
        "sales_files": "Arquivos de vendas",
        "upload_help": "Os arquivos devem conter data, produto, quantidade, preço, vendedor e região, ainda que os nomes das colunas sejam diferentes.",
        "no_files": "Ainda não tem arquivos?",
        "demo_caption": "Use os três relatórios inconsistentes incluídos no projeto.",
        "load_demo": "Carregar demonstração",
        "process_files": "Processar arquivos enviados",
        "executive": "Visão executiva",
        "files": "Arquivos",
        "valid_records": "Registros válidos",
        "rejected": "Rejeitados",
        "quality": "Qualidade",
        "revenue": "Faturamento",
        "quality_high": "Qualidade alta: pelo menos 90% dos registros passaram pelas regras.",
        "quality_medium": "Qualidade moderada: revise os registros rejeitados antes de usar a base.",
        "quality_low": "Qualidade baixa: a base exige correções antes da análise.",
        "dashboard": "Painel",
        "data_quality": "Qualidade dos dados",
        "audit": "Auditoria",
        "consolidated_data": "Dados consolidados",
        "monthly_revenue": "Faturamento mensal",
        "products_revenue": "Produtos por faturamento",
        "rejected_title": "Registros rejeitados e motivo",
        "rejected_caption": "Cada linha mantém o arquivo e o número da linha original para facilitar a correção.",
        "anomalies": "Vendas sinalizadas como anomalias",
        "log": "Log por arquivo",
        "log_info": "O log mostra quais arquivos foram lidos e quantas linhas foram aceitas ou rejeitadas.",
        "ready_data": "Base pronta para análise",
        "download": "Baixar relatório auditável",
        "footer": "Dados processados localmente durante a sessão. Nenhum arquivo é armazenado pela aplicação.",
        "processing_error": "Não foi possível processar os arquivos",
    },
    "en": {
        "page_title": "DataTrust | Report validation",
        "language": "Language / Idioma",
        "sidebar_subtitle": "Data consolidation and quality",
        "system_checks": "The system checks",
        "check_headers": "Different column headers",
        "check_dates": "Dates and currencies",
        "check_required": "Required fields",
        "check_duplicates": "Duplicates",
        "check_outliers": "Out-of-pattern values",
        "built_with": "Demo project built with Python, pandas, and Streamlit.",
        "eyebrow": "Data quality automation",
        "hero_title": "Report consolidator and validator",
        "hero_text": "Turn inconsistent CSV and Excel files into a single, validated, and traceable dataset — ready for analysis and audit.",
        "step1_title": "Upload reports",
        "step1_text": "Select multiple CSV or Excel files, even when their headers differ.",
        "step2_title": "Validate automatically",
        "step2_text": "The system standardizes data and separates errors with clear reasons.",
        "step3_title": "Download the result",
        "step3_text": "Get an auditable Excel report with metrics, valid data, and rejections.",
        "start": "Start processing",
        "sales_files": "Sales reports",
        "upload_help": "Files must contain date, product, quantity, price, salesperson, and region, even if column names differ.",
        "no_files": "No files yet?",
        "demo_caption": "Use the three inconsistent sample reports included in the project.",
        "load_demo": "Load demo data",
        "process_files": "Process uploaded files",
        "executive": "Executive overview",
        "files": "Files",
        "valid_records": "Valid records",
        "rejected": "Rejected",
        "quality": "Quality",
        "revenue": "Revenue",
        "quality_high": "High quality: at least 90% of records passed the validation rules.",
        "quality_medium": "Moderate quality: review rejected records before using the dataset.",
        "quality_low": "Low quality: the dataset requires corrections before analysis.",
        "dashboard": "Dashboard",
        "data_quality": "Data quality",
        "audit": "Audit",
        "consolidated_data": "Consolidated data",
        "monthly_revenue": "Monthly revenue",
        "products_revenue": "Revenue by product",
        "rejected_title": "Rejected records and reasons",
        "rejected_caption": "Each row keeps the source file and original row number to simplify correction.",
        "anomalies": "Sales flagged as anomalies",
        "log": "File processing log",
        "log_info": "The log shows which files were read and how many rows were accepted or rejected.",
        "ready_data": "Analysis-ready dataset",
        "download": "Download auditable report",
        "footer": "Data is processed locally during the session. No uploaded file is stored by the application.",
        "processing_error": "The files could not be processed",
    },
    "es": {
        "page_title": "DataTrust | Validación de informes",
        "language": "Idioma / Language",
        "sidebar_subtitle": "Consolidación y calidad de datos",
        "system_checks": "El sistema verifica",
        "check_headers": "Encabezados diferentes",
        "check_dates": "Fechas y monedas",
        "check_required": "Campos obligatorios",
        "check_duplicates": "Duplicados",
        "check_outliers": "Valores fuera del patrón",
        "built_with": "Proyecto demostrativo desarrollado con Python, pandas y Streamlit.",
        "eyebrow": "Automatización de calidad de datos",
        "hero_title": "Consolidador y validador de informes",
        "hero_text": "Transforme archivos CSV y Excel inconsistentes en una base única, validada y trazable — lista para análisis y auditoría.",
        "step1_title": "Suba los informes",
        "step1_text": "Seleccione varios archivos CSV o Excel, incluso con encabezados diferentes.",
        "step2_title": "Valide automáticamente",
        "step2_text": "El sistema estandariza los datos y separa los errores con sus motivos.",
        "step3_title": "Descargue el resultado",
        "step3_text": "Obtenga un Excel auditable con indicadores, datos válidos y rechazos.",
        "start": "Comenzar procesamiento",
        "sales_files": "Informes de ventas",
        "upload_help": "Los archivos deben contener fecha, producto, cantidad, precio, vendedor y región, aunque los nombres de las columnas sean diferentes.",
        "no_files": "¿Todavía no tiene archivos?",
        "demo_caption": "Use los tres informes inconsistentes incluidos en el proyecto.",
        "load_demo": "Cargar demostración",
        "process_files": "Procesar archivos subidos",
        "executive": "Resumen ejecutivo",
        "files": "Archivos",
        "valid_records": "Registros válidos",
        "rejected": "Rechazados",
        "quality": "Calidad",
        "revenue": "Facturación",
        "quality_high": "Calidad alta: al menos el 90% de los registros superó las reglas.",
        "quality_medium": "Calidad moderada: revise los registros rechazados antes de usar la base.",
        "quality_low": "Calidad baja: la base requiere correcciones antes del análisis.",
        "dashboard": "Panel",
        "data_quality": "Calidad de los datos",
        "audit": "Auditoría",
        "consolidated_data": "Datos consolidados",
        "monthly_revenue": "Facturación mensual",
        "products_revenue": "Facturación por producto",
        "rejected_title": "Registros rechazados y motivos",
        "rejected_caption": "Cada fila conserva el archivo y el número de línea original para facilitar la corrección.",
        "anomalies": "Ventas marcadas como anomalías",
        "log": "Registro por archivo",
        "log_info": "El registro muestra qué archivos fueron leídos y cuántas filas fueron aceptadas o rechazadas.",
        "ready_data": "Base lista para análisis",
        "download": "Descargar informe auditable",
        "footer": "Los datos se procesan localmente durante la sesión. La aplicación no almacena los archivos subidos.",
        "processing_error": "No fue posible procesar los archivos",
    },
}


COLUMN_TRANSLATIONS = {
    "pt": {
        "arquivo_origem": "Arquivo de origem", "linha_origem": "Linha de origem", "data": "Data",
        "produto": "Produto", "quantidade": "Quantidade", "preco_unitario": "Preço unitário",
        "vendedor": "Vendedor", "regiao": "Região", "valor_total": "Valor total",
        "motivo_erro": "Motivo do erro", "periodo": "Período", "faturamento": "Faturamento",
        "unidades": "Unidades", "registros": "Registros", "variacao_faturamento_pct": "Variação do faturamento",
        "vendas": "Vendas", "motivo_anomalia": "Motivo da anomalia", "arquivo": "Arquivo",
        "status": "Status", "linhas": "Linhas", "validas": "Válidas", "rejeitadas": "Rejeitadas", "mensagem": "Mensagem",
        "indicador": "Indicador", "valor": "Valor",
    },
    "en": {
        "arquivo_origem": "Source file", "linha_origem": "Source row", "data": "Date",
        "produto": "Product", "quantidade": "Quantity", "preco_unitario": "Unit price",
        "vendedor": "Salesperson", "regiao": "Region", "valor_total": "Total value",
        "motivo_erro": "Error reason", "periodo": "Period", "faturamento": "Revenue",
        "unidades": "Units", "registros": "Records", "variacao_faturamento_pct": "Revenue change",
        "vendas": "Sales", "motivo_anomalia": "Anomaly reason", "arquivo": "File",
        "status": "Status", "linhas": "Rows", "validas": "Valid", "rejeitadas": "Rejected", "mensagem": "Message",
        "indicador": "Metric", "valor": "Value",
    },
    "es": {
        "arquivo_origem": "Archivo de origen", "linha_origem": "Fila de origen", "data": "Fecha",
        "produto": "Producto", "quantidade": "Cantidad", "preco_unitario": "Precio unitario",
        "vendedor": "Vendedor", "regiao": "Región", "valor_total": "Valor total",
        "motivo_erro": "Motivo del error", "periodo": "Período", "faturamento": "Facturación",
        "unidades": "Unidades", "registros": "Registros", "variacao_faturamento_pct": "Variación de facturación",
        "vendas": "Ventas", "motivo_anomalia": "Motivo de anomalía", "arquivo": "Archivo",
        "status": "Estado", "linhas": "Filas", "validas": "Válidas", "rejeitadas": "Rechazadas", "mensagem": "Mensaje",
        "indicador": "Indicador", "valor": "Valor",
    },
}


VALUE_TRANSLATIONS = {
    "pt": {
        "arquivos_processados": "arquivos processados", "registros_validos": "registros válidos",
        "registros_rejeitados": "registros rejeitados", "taxa_qualidade": "taxa de qualidade",
        "faturamento_total": "faturamento total", "unidades_vendidas": "unidades vendidas",
    },
    "en": {
        "data inválida ou ausente": "invalid or missing date",
        "produto ausente": "missing product", "vendedor ausente": "missing salesperson",
        "região ausente": "missing region", "quantidade inválida ou ausente": "invalid or missing quantity",
        "quantidade deve ser positiva": "quantity must be positive", "preço inválido ou ausente": "invalid or missing price",
        "preço não pode ser negativo": "price cannot be negative", "registro duplicado": "duplicate record",
        "processado": "processed", "falha": "failed",
        "arquivos_processados": "files processed", "registros_validos": "valid records",
        "registros_rejeitados": "rejected records", "taxa_qualidade": "quality rate",
        "faturamento_total": "total revenue", "unidades_vendidas": "units sold",
    },
    "es": {
        "data inválida ou ausente": "fecha inválida o ausente",
        "produto ausente": "producto ausente", "vendedor ausente": "vendedor ausente",
        "região ausente": "región ausente", "quantidade inválida ou ausente": "cantidad inválida o ausente",
        "quantidade deve ser positiva": "la cantidad debe ser positiva", "preço inválido ou ausente": "precio inválido o ausente",
        "preço não pode ser negativo": "el precio no puede ser negativo", "registro duplicado": "registro duplicado",
        "processado": "procesado", "falha": "fallo",
        "arquivos_processados": "archivos procesados", "registros_validos": "registros válidos",
        "registros_rejeitados": "registros rechazados", "taxa_qualidade": "tasa de calidad",
        "faturamento_total": "facturación total", "unidades_vendidas": "unidades vendidas",
    },
}


SHEET_NAMES = {
    "pt": ["Resumo", "Dados Consolidados", "Registros Rejeitados", "Comparação Mensal", "Produtos", "Anomalias", "Log Processamento"],
    "en": ["Summary", "Consolidated Data", "Rejected Records", "Monthly Comparison", "Products", "Anomalies", "Processing Log"],
    "es": ["Resumen", "Datos Consolidados", "Registros Rechazados", "Comparación Mensual", "Productos", "Anomalías", "Registro de Procesamiento"],
}


def t(language: str, key: str) -> str:
    return TEXTS[language][key]


def translate_dataframe(dataframe: pd.DataFrame, language: str) -> pd.DataFrame:
    translated = dataframe.copy()
    replacements = VALUE_TRANSLATIONS[language]
    for column in translated.select_dtypes(include=["object", "string"]).columns:
        translated[column] = translated[column].apply(
            lambda value: _translate_value(value, replacements, language)
        )
    return translated.rename(columns=COLUMN_TRANSLATIONS[language])


def _translate_value(value: object, replacements: dict[str, str], language: str) -> object:
    if not isinstance(value, str):
        return value
    result = value
    for source, target in replacements.items():
        result = result.replace(source, target)
    if language != "pt" and "valor acima do percentil 95" in result:
        prefix = "value above the 95th percentile" if language == "en" else "valor superior al percentil 95"
        result = result.replace("valor acima do percentil 95", prefix)
    return result
