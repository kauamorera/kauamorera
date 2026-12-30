"""Conteúdo editável do perfil do GitHub.

Separe seus textos, serviços e projetos aqui para facilitar a manutenção.
Depois de alterar este arquivo, execute:

    python profile/gen_assets.py
"""

# ---------------------------------------------------------------- Cabeçalho

INITIALS = "KMB"
NAME = "Kauã Morera Baldin"
ROLE = "Desenvolvedor TOTVS Protheus & Software"
TAGLINE = "ADVPL · TLPP · SQL · Angular · PO UI · Integrações e automação"
PLACE = "Caxias do Sul (RS) · Desenvolvimento de Sistemas (FSG)"

# ---------------------------------------------------------------- Sobre

ABOUT = (
    "Estudante de Desenvolvimento de Sistemas na FSG (EAD) e profissional de TI "
    "em Caxias do Sul (RS), atuando com o ERP TOTVS Protheus. Desenvolvo e customizo "
    "rotinas em ADVPL e TLPP, consultas SQL, relatórios e integrações entre processos, "
    "além de explorar desenvolvimento web com Angular, PO UI e automação de tarefas."
)

HIGHLIGHTS = [
    "Rotinas em ADVPL e TLPP no Protheus",
    "Consultas, dados e relatórios SQL",
    "Interfaces web com Angular e PO UI",
]

# ---------------------------------------------------------------- O que eu faço

# (ícone, título, descrição)
# Ícones disponíveis em gen_assets.py: "erp", "data", "web", "auto"
SERVICES = [
    (
        "erp",
        "TOTVS Protheus (ADVPL & TLPP)",
        "Desenvolvimento, customização e evolução de rotinas sob medida no ERP.",
    ),
    (
        "data",
        "Banco de dados e relatórios",
        "Consultas otimizadas em SQL, manipulação de dados e relatórios gerenciais.",
    ),
    (
        "web",
        "Aplicações web e PO UI",
        "Interfaces limpas e funcionais com Angular, PO UI, JavaScript, HTML e CSS.",
    ),
    (
        "auto",
        "Integrações e automação",
        "Conexão entre processos do ERP e automação para eliminar tarefas manuais.",
    ),
]

# ---------------------------------------------------------------- Projetos em destaque

# Deixe vazio por enquanto para exibir o card "Em breve" automaticamente.
# Quando quiser adicionar projetos, preencha tuplas no formato:
#   (arquivo, categoria, nome, descrição, [tecnologias], selo)
#
# Exemplo:
# PROJECTS = [
#     (
#         "protheus-api",
#         "ERP · Integração",
#         "API REST TLPP",
#         "Serviços REST no TOTVS Protheus para consulta e integração segura entre módulos.",
#         ["TLPP", "ADVPL", "SQL", "PO UI"],
#         "NO AR",
#     ),
# ]
PROJECTS: list[tuple[str, str, str, str, list[str], str]] = []

PROJECTS_EMPTY_TITLE = "Projetos em destaque em breve"
PROJECTS_EMPTY_DESC = (
    "Organizando projetos pessoais, estudos acadêmicos e soluções voltadas ao "
    "ecossistema TOTVS Protheus e desenvolvimento web para publicação por aqui."
)
PROJECTS_EMPTY_BADGE = "EM BREVE"

# ---------------------------------------------------------------- Títulos das seções

TITLES = [
    ("about", "01", "Sobre"),
    ("services", "02", "O que eu faço"),
    ("projects", "03", "Projetos em destaque"),
    ("more", "04", "Outros projetos e estudos"),
    ("stack", "05", "Tecnologias"),
    ("stats", "06", "Atividade"),
    ("contact", "07", "Contato"),
]

# ---------------------------------------------------------------- Rodapé

FOOTER_LEFT = "Obrigado pela visita"
FOOTER_RIGHT = "Kauã Morera Baldin · Caxias do Sul (RS)"
