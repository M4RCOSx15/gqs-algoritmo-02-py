Gerador de Senhas Seguras e Tokens Criptográficos

## O que o Código faz?

O algoritmo utiliza a biblioteca nativa `secrets` do Python para gerar tokens criptograficamente seguros e combinar diferentes formatos de codificação (Hexadecimal e URL-Safe). Ele gera duas sub-senhas com padrões distintos, combina ambas para formar uma senha completa de alta entropia e exibe no terminal a senha final concatenada e suas partes individuais.

## Rodando o Algoritmo Localmente

### Pré-Requisitos

* Repositório do projeto clonado na sua máquina.
* Python versão 3.12 ou superior.

### Clonando o Repositório

Para clonar o repositório localmente, copie o link diretamente do GitHub e rode o seguinte comando:

```bash
git clone https://github.com/cavalcante-dev/gqs-algoritmo-02-py.git
```

Ou faça o download do arquivo ZIP diretamente pelo GitHub.

### Instalando o Python

#### Windows

1. Visite a página oficial de instalação do Python.
2. Faça o download da versão mais recente para Windows.
3. Execute o instalador e certifique-se de marcar a opção **"Add Python to PATH"**.
4. Clique em **Install Now**.
5. Verifique a instalação abrindo o Prompt de Comando e digitando:

```cmd
python --version
```

### Rodando o Projeto

Com o projeto clonado localmente, abra o Command Prompt ou PowerShell na pasta do projeto e rode o comando:

```cmd
python gerador_senhas.py
```

## Resultado da Execução

Na saída, o programa exibe a senha composta gerada, seguida por divisores visuais e as duas chaves individuais geradas pelo módulo `secrets`.

**Exemplo de Saída:**

```text
a3f8b91c2eX_9a1B2c
----------------
a3f8b91c2e
X_9a1B2c
----------------
```

## Análise de Comportamento do Algoritmo

### import secrets

O código utiliza a biblioteca padrão `secrets`, desenvolvida especificamente para geração de dados aleatórios criptograficamente seguros (CSPRNG), garantindo imprevisibilidade ideal para gerenciamento de senhas, chaves de autenticação e tokens.

### Fluxo de Execução

1. **Geração da Primeira Parte (`senha1`):**
   A função `secrets.token_hex(5)` gera uma string em formato hexadecimal aleatório a partir de 5 bytes de dados (resultando em 10 caracteres hexadecimais).

2. **Geração da Segunda Parte (`senha2`):**
   A função `secrets.token_urlsafe(5)` gera uma string codificada em Base64 URL-safe a partir de 5 bytes de dados, produzindo uma cadeia de caracteres segura para uso em URLs.

3. **Concatenação (`senhacompleta`):**
   As variáveis `senha1` e `senha2` são concatenadas (`senha1 + senha2`), fundindo o padrão hexadecimal com o padrão URL-safe para formar uma senha final mais robusta e diversa.

4. **Exibição no Terminal:**
   O script imprime no terminal a `senhacompleta` e, em seguida, exibe cada componente (`senha1` e `senha2`) separado por linhas demarcadoras (`----------------`).

---

README redigido por Marcos.
