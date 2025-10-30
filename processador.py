import re
import os
from docx import Document

def extrair_texto_docx(caminho_arquivo):
    try:
        doc = Document(caminho_arquivo)
        texto_completo = []
        for paragrafo in doc.paragraphs:
            if paragrafo.text.strip():
                texto_completo.append(paragrafo.text.strip())
        for tabela in doc.tables:
            for linha in tabela.rows:
                for celula in linha.cells:
                    if celula.text.strip():
                        texto_completo.append(celula.text.strip())
        return '\n'.join(texto_completo)
    except Exception as e:
        print(f"✗ Erro ao ler {caminho_arquivo}: {str(e)}")
        return ""

def extrair_dados_contatos(texto):
    contatos = []
    linhas = texto.split('\n')
    i = 0
    while i < len(linhas):
        linha = linhas[i].strip()
        if not linha:
            i += 1
            continue
        nome = ''
        endereco = ''
        email = ''
        telefone = ''
        cep = ''
        email_search = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', linha)
        if email_search:
            email = email_search.group(0).strip('<>() ')
            linha = linha.replace(email, '').replace('<>', '').strip()
        if not email and re.match(r'^(Rua|Avenida|Av\b|Travessa|Estrada|Quadra|Praça|Área|Alameda|Major|Rodovia|CEP|\d+|Q\. )', linha):
            endereco = linha
        elif not email:
            combinado = re.match(r'^([A-Za-zÀ-ÿ .-]{2,50})[ ,-]+(.*)$', linha)
            if combinado and len(combinado.group(2)) > 7:
                nome = combinado.group(1).strip()
                endereco = combinado.group(2).strip()
            else:
                nome = linha
        for j in range(i+1, min(i+15, len(linhas))):
            linha_atual = linhas[j].strip()
            if not linha_atual:
                continue
            if not email:
                email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', linha_atual)
                if email_match:
                    email = email_match.group(0).strip('<>() ')
            if not telefone:
                tel_match = re.search(r'\(?\d{2}\)?[\s\-]?\d?\.?\d{4,5}[\s\-]?\d{4}', linha_atual)
                if tel_match:
                    telefone = tel_match.group(0)
            if not cep:
                cep_match = re.search(r'\d{5}[-\.\s]?\d{3}|\d{8}', linha_atual)
                if cep_match:
                    cep = cep_match.group(0)
        if email:
            contatos.append({
                'Nome': nome,
                'Endereco': endereco,
                'Email': email,
                'Telefone': telefone,
                'CEP': cep
            })
        i += 1
    return contatos

def processar_arquivo(caminho_arquivo):
    try:
        if caminho_arquivo.lower().endswith('.docx'):
            texto = extrair_texto_docx(caminho_arquivo)
            if texto:
                return extrair_dados_contatos(texto)
            else:
                return []
        else:
            encodings = ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252']
            texto = None
            for encoding in encodings:
                try:
                    with open(caminho_arquivo, 'r', encoding=encoding) as f:
                        texto = f.read()
                    break
                except UnicodeDecodeError:
                    continue
            if texto is None:
                return []
            return extrair_dados_contatos(texto)
    except Exception as e:
        print(f"✗ Erro ao processar {caminho_arquivo}: {str(e)}")
        return []
