#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Limpador Simples de Arquivos/Pastas

Script simples para apagar arquivos e pastas especificas.
Ideal para agendar rotinas de limpeza.

Uso:
    python limpador_simples.py
"""

import os
import shutil
import logging
from pathlib import Path
from datetime import datetime


# =============================================================================
# IMPORTA CONFIGURACOES DO ARQUIVO SEPARADO
# =============================================================================

try:
    from config_limpeza import *
    print("OK - Configuracoes carregadas de config_limpeza.py")
except ImportError:
    print("AVISO - Arquivo config_limpeza.py nao encontrado. Usando configuracoes padrao.")
    
    # Configuracoes padrao se nao houver arquivo de config
    ARQUIVOS_PARA_APAGAR = []
    PASTAS_PARA_APAGAR = []
    PADROES_ARQUIVOS = []
    LIMPEZA_POR_EXTENSAO = {}
    CACHE_FOLDERS = []
    
    # Configuracoes basicas
    LOG_FILE = "limpeza.log"
    SIMULAR = False
    USAR_USUARIO_ATUAL = True

# =============================================================================
# CODIGO PRINCIPAL
# =============================================================================

def configurar_log():
    """Configura o sistema de log."""
    if not LOG_FILE:
        return
    
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        encoding='utf-8'
    )
    
    # Tambem exibir no console
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    formatter = logging.Formatter('%(levelname)s: %(message)s')
    console.setFormatter(formatter)
    logging.getLogger('').addHandler(console)


def substituir_usuario(caminho):
    """Substitui {usuario} pelo nome do usuario atual."""
    if USAR_USUARIO_ATUAL and '{usuario}' in caminho:
        import getpass
        return caminho.replace('{usuario}', getpass.getuser())
    return caminho


def apagar_arquivo(caminho):
    """Apaga um arquivo especifico."""
    caminho = substituir_usuario(caminho)
    arquivo = Path(caminho)
    
    if not arquivo.exists():
        logging.info(f"Arquivo nao existe: {arquivo}")
        return False
    
    if not arquivo.is_file():
        logging.warning(f"Nao e um arquivo: {arquivo}")
        return False
    
    try:
        if SIMULAR:
            logging.info(f"[SIMULACAO] Apagaria arquivo: {arquivo}")
        else:
            arquivo.unlink()
            logging.info(f"Arquivo apagado: {arquivo}")
        return True
    except Exception as e:
        logging.error(f"Erro ao apagar arquivo {arquivo}: {e}")
        return False


def apagar_pasta(caminho):
    """Apaga uma pasta e todo seu conteudo."""
    caminho = substituir_usuario(caminho)
    pasta = Path(caminho)
    
    if not pasta.exists():
        logging.info(f"Pasta nao existe: {pasta}")
        return False
    
    if not pasta.is_dir():
        logging.warning(f"Nao e uma pasta: {pasta}")
        return False
    
    try:
        if SIMULAR:
            # Contar arquivos na pasta para simulacao
            total_arquivos = sum(1 for f in pasta.rglob('*') if f.is_file())
            logging.info(f"[SIMULACAO] Apagaria pasta com {total_arquivos} arquivos: {pasta}")
        else:
            shutil.rmtree(pasta)
            logging.info(f"Pasta apagada: {pasta}")
        return True
    except Exception as e:
        logging.error(f"Erro ao apagar pasta {pasta}: {e}")
        return False


def apagar_por_padrao(padrao):
    """Apaga arquivos que correspondem ao padrao."""
    import glob
    
    padrao = substituir_usuario(padrao)
    arquivos = glob.glob(padrao)
    
    if not arquivos:
        logging.info(f"Nenhum arquivo encontrado para o padrao: {padrao}")
        return 0
    
    apagados = 0
    for arquivo in arquivos:
        caminho = Path(arquivo)
        if caminho.is_file():
            try:
                if SIMULAR:
                    logging.info(f"[SIMULACAO] Apagaria: {caminho}")
                else:
                    caminho.unlink()
                    logging.info(f"Arquivo apagado: {caminho}")
                apagados += 1
            except Exception as e:
                logging.error(f"Erro ao apagar {caminho}: {e}")
    
    return apagados


def apagar_por_extensao(diretorio, extensoes):
    """Apaga arquivos por extensao em um diretorio."""
    diretorio = substituir_usuario(diretorio)
    pasta = Path(diretorio)
    
    if not pasta.exists() or not pasta.is_dir():
        logging.warning(f"Diretorio nao existe: {pasta}")
        return 0
    
    apagados = 0
    for extensao in extensoes:
        if not extensao.startswith('.'):
            extensao = '.' + extensao
        
        padrao = pasta / f"*{extensao}"
        for arquivo in pasta.glob(f"*{extensao}"):
            if arquivo.is_file():
                try:
                    if SIMULAR:
                        logging.info(f"[SIMULACAO] Apagaria: {arquivo}")
                    else:
                        arquivo.unlink()
                        logging.info(f"Arquivo apagado: {arquivo}")
                    apagados += 1
                except Exception as e:
                    logging.error(f"Erro ao apagar {arquivo}: {e}")
    
    return apagados


def limpar_cache(pasta_cache):
    """Limpa uma pasta de cache (apaga conteudo, mantem a pasta)."""
    pasta_cache = substituir_usuario(pasta_cache)
    pasta = Path(pasta_cache)
    
    if not pasta.exists() or not pasta.is_dir():
        logging.info(f"Pasta de cache nao existe: {pasta}")
        return 0
    
    apagados = 0
    try:
        for item in pasta.iterdir():
            try:
                if item.is_file():
                    if SIMULAR:
                        logging.info(f"[SIMULACAO] Apagaria arquivo: {item}")
                    else:
                        item.unlink()
                        logging.info(f"Arquivo apagado: {item}")
                    apagados += 1
                elif item.is_dir():
                    if SIMULAR:
                        total = sum(1 for f in item.rglob('*') if f.is_file())
                        logging.info(f"[SIMULACAO] Apagaria pasta com {total} arquivos: {item}")
                    else:
                        shutil.rmtree(item)
                        logging.info(f"Subpasta apagada: {item}")
                    apagados += 1
            except Exception as e:
                logging.error(f"Erro ao processar {item}: {e}")
    except Exception as e:
        logging.error(f"Erro ao acessar pasta {pasta}: {e}")
    
    return apagados


def main():
    """Funcao principal."""
    configurar_log()
    
    inicio = datetime.now()
    modo = "SIMULACAO" if SIMULAR else "EXECUCAO"
    
    logging.info("=" * 50)
    logging.info(f"LIMPEZA DE ARQUIVOS INICIADA - {modo}")
    logging.info(f"Data/Hora: {inicio.strftime('%Y-%m-%d %H:%M:%S')}")
    logging.info("=" * 50)
    
    total_processados = 0
    
    # 1. Apagar arquivos especificos
    if ARQUIVOS_PARA_APAGAR:
        logging.info("\n1. APAGANDO ARQUIVOS ESPECIFICOS:")
        for arquivo in ARQUIVOS_PARA_APAGAR:
            if arquivo.strip():  # Ignora linhas vazias
                if apagar_arquivo(arquivo):
                    total_processados += 1
    
    # 2. Apagar pastas especificas
    if PASTAS_PARA_APAGAR:
        logging.info("\n2. APAGANDO PASTAS ESPECIFICAS:")
        for pasta in PASTAS_PARA_APAGAR:
            if pasta.strip():  # Ignora linhas vazias
                if apagar_pasta(pasta):
                    total_processados += 1
    
    # 3. Apagar por padroes
    if PADROES_ARQUIVOS:
        logging.info("\n3. APAGANDO POR PADROES:")
        for padrao in PADROES_ARQUIVOS:
            if padrao.strip():  # Ignora linhas vazias
                apagados = apagar_por_padrao(padrao)
                total_processados += apagados
    
    # 4. Apagar por extensoes
    if LIMPEZA_POR_EXTENSAO:
        logging.info("\n4. APAGANDO POR EXTENSOES:")
        for diretorio, extensoes in LIMPEZA_POR_EXTENSAO.items():
            if diretorio.strip():  # Ignora linhas vazias
                apagados = apagar_por_extensao(diretorio, extensoes)
                total_processados += apagados
    
    # 5. Limpar pastas de cache
    if CACHE_FOLDERS:
        logging.info("\n5. LIMPANDO CACHE:")
        for pasta in CACHE_FOLDERS:
            if pasta.strip():  # Ignora linhas vazias
                apagados = limpar_cache(pasta)
                total_processados += apagados
    
    # Relatorio final
    fim = datetime.now()
    duracao = fim - inicio
    
    logging.info("\n" + "=" * 50)
    logging.info("RELATORIO FINAL:")
    logging.info(f"Modo: {modo}")
    logging.info(f"Itens processados: {total_processados}")
    logging.info(f"Tempo decorrido: {duracao.total_seconds():.2f} segundos")
    logging.info(f"Finalizado em: {fim.strftime('%Y-%m-%d %H:%M:%S')}")
    logging.info("=" * 50)
    
    if SIMULAR:
        print("\nAVISO: Esta foi apenas uma SIMULACAO!")
        print("       Para executar de verdade, altere SIMULAR = False no codigo")


if __name__ == '__main__':
    main()