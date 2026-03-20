# Limpador Simples de Arquivos

Sistema simples e direto para apagar arquivos e pastas específicas. Ideal para agendar rotinas de limpeza.

## 🚀 Como Usar (Rápido)

1. **Configure** o arquivo `config_limpeza.py` com os caminhos que quer limpar
2. **Execute** `python limpador_simples.py` (ou agende pelo Agendador de Tarefas)
3. **Teste sempre** com `SIMULAR = True` primeiro!

## 📁 Arquivos

- `limpador_simples.py` - Script principal
- `config_limpeza.py` - Suas configurações (crie ou edite este arquivo)
- `exemplo_anydesk.py` - Exemplo pronto para AnyDesk

## ⚙️ Configuração

Crie/edite o arquivo `config_limpeza.py`:

```python
# Configuração básica
import getpass
SIMULAR = True  # Mude para False para executar
USUARIO = getpass.getuser()  # Usuário detectado automaticamente

# Arquivos específicos para apagar
ARQUIVOS_PARA_APAGAR = [
    r"C:\temp\arquivo_velho.txt",
    fr"C:\Users\{USUARIO}\Desktop\lixo.doc",
]

# Pastas específicas para apagar
PASTAS_PARA_APAGAR = [
    r"C:\temp\pasta_velha",
]

# Padrões com wildcards
PADROES_ARQUIVOS = [
    r"C:\temp\*.tmp",       # Todos os .tmp
    r"C:\logs\*.log",       # Todos os .log
]

# Por extensão
LIMPEZA_POR_EXTENSAO = {
    r"C:\Downloads": ['.tmp', '.bak', '.old']
}

# Cache (limpa conteúdo, mantém pasta)
CACHE_FOLDERS = [
    fr"C:\Users\{USUARIO}\AppData\Local\Temp",
]
```

## 🔥 Exemplo Prático - AnyDesk

Para limpar cache do AnyDesk:

1. Copie `exemplo_anydesk.py` como `config_limpeza.py` (ou ajuste o config existente)
2. Execute `python limpador_simples.py`
3. Verifique o log em `limpeza_anydesk.log`

---
*O usuário do Windows é detectado automaticamente usando getpass.getuser(). O arquivo executar_limpeza.bat é opcional.*

## ⚠️ IMPORTANTE

- **SEMPRE** teste com `SIMULAR = True` primeiro
- Use `{usuario}` nos caminhos para substituir automaticamente
- Verifique o arquivo de log após execução
- Para agendar: use Agendador de Tarefas do Windows

## 📝 Agendamento

Para executar automaticamente:

1. Abra "Agendador de Tarefas" do Windows
2. Criar Tarefa Básica
3. Ação: "Iniciar um programa"
4. Programa: `python`
5. Argumentos: `limpador_simples.py`
6. Iniciar em: `C:\caminho\para\seu\projeto`

## 🛡️ Segurança

- Sempre testa em modo simulação primeiro
- Gera log de todas as operações
- Não apaga arquivos importantes por padrão
- Use caminhos absolutos para evitar erros

## 📊 Log

O arquivo de log mostra:
- Data/hora de execução
- Modo (simulação ou execução)
- Cada arquivo/pasta processada
- Erros encontrados
- Resumo final

Exemplo de saída:
```
INFO: [SIMULAÇÃO] Apagaria arquivo: C:\temp\arquivo.tmp
INFO: Pasta não existe: C:\cache_inexistente
INFO: Arquivo apagado: C:\Downloads\arquivo.bak
INFO: Total processados: 15 itens
```