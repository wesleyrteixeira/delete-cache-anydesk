# =============================================================================
# CONFIGURAÇÃO SIMPLES PARA LIMPEZA
# =============================================================================

import getpass
# CONFIGURAÇÕES GERAIS
SIMULAR = False                    # ⚠️ MUDE PARA False PARA EXECUTAR DE VERDADE
LOG_FILE = "limpeza.log"           # Arquivo de log
USAR_USUARIO_ATUAL = True          # Substitui {usuario} automaticamente
USUARIO = getpass.getuser()        # Obtém o usuário atual automaticamente

# =============================================================================
# EXEMPLO PRÁTICO - DESCOMENTE O QUE VOCÊ QUER USAR
# =============================================================================

# Arquivos específicos para apagar
ARQUIVOS_PARA_APAGAR = [
    # r"C:\temp\arquivo_teste.txt",  # Descomente para usar
]

# Pastas específicas para apagar completamente
PASTAS_PARA_APAGAR = [
    # r"C:\temp\pasta_teste",        # Descomente para usar
]

# Arquivos por padrão (wildcards)
PADROES_ARQUIVOS = [
    r"C:\temp\*.tmp",               # Todos os .tmp em C:\temp (se existir)
    # r"C:\Users\{usuario}\Desktop\*.bak",  # Descomente para usar
]

# Limpar por extensão
LIMPEZA_POR_EXTENSAO = {
    # r"C:\Downloads": ['.tmp', '.bak'],     # Descomente para usar
}

# Pastas de cache (limpa conteúdo, mantém pasta)
CACHE_FOLDERS = [
    fr"C:\Users\{USUARIO}\AppData\Roaming\AnyDesk\cache",
    fr"C:\Users\{USUARIO}\AppData\Roaming\AnyDesk\msg_thumbnails",  
    fr"C:\Users\{USUARIO}\AppData\Roaming\AnyDesk\thumbnails",
    fr'C:\Users\{USUARIO}\AppData\Roaming\AnyDesk\chat',
    fr'C:\Users\{USUARIO}\AppData\Roaming\AnyDesk\global_cache'
    # Descomente para usar
]

# =============================================================================
# CONFIGURAÇÕES ESPECÍFICAS PARA ANYDESK
# =============================================================================

# Se você quer limpar especificamente o AnyDesk, descomente as linhas abaixo:
ANYDESK_CACHE = [
    # r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\cache",
    # r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\thumbnails", 
    # r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\logs",
    # r"C:\ProgramData\AnyDesk\recordings",
]

# Arquivos específicos do AnyDesk para limpar:
ANYDESK_ARQUIVOS = [
    # r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\*.log",
    # r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\*.tmp",
    # r"C:\ProgramData\AnyDesk\*.backup",
]

# =============================================================================
# EXEMPLOS PRÁTICOS PRONTOS PARA USAR
# =============================================================================

# Descomente os blocos que você quer usar:

# --- LIMPEZA BÁSICA DO WINDOWS ---
# CACHE_FOLDERS = [
#     r"C:\Users\{usuario}\AppData\Local\Temp",
#     r"C:\Windows\Temp",
# ]
# 
# PADROES_ARQUIVOS = [
#     r"C:\Users\{usuario}\AppData\Local\Temp\*.*",
#     r"C:\Windows\Temp\*.*",
# ]

# --- LIMPEZA DE DOWNLOADS ---
# LIMPEZA_POR_EXTENSAO = {
#     r"C:\Users\{usuario}\Downloads": ['.tmp', '.temp', '.crdownload', '.part', '.bak']
# }

# --- LIMPEZA DE DESENVOLVIMENTO PYTHON ---
# PADROES_ARQUIVOS = [
#     r"C:\projetos\**\*.pyc",
#     r"C:\projetos\**\__pycache__\*.*",
# ]
# 
# PASTAS_PARA_APAGAR = [
#     # Remova __pycache__ recursivamente (cuidado!)
# ]

# --- LIMPEZA COMPLETA ANYDESK ---
# CACHE_FOLDERS = [
#     r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\cache",
#     r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\thumbnails",
# ]
# 
# PADROES_ARQUIVOS = [
#     r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\*.log",
#     r"C:\Users\{usuario}\AppData\Roaming\AnyDesk\*.tmp",
#     r"C:\ProgramData\AnyDesk\*.backup",
# ]