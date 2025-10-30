from flask import Flask, request, send_file, render_template
import os
import pandas as pd
import time
import zipfile
from processador import processar_arquivo

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
CSV_FOLDER = 'contatos_csvs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CSV_FOLDER, exist_ok=True)

def salvar_csv_lotes_df(df, tamanho_lote=100):
    total = len(df)
    arquivos = []
    for i in range(0, total, tamanho_lote):
        parte = df.iloc[i:i+tamanho_lote]
        nome = os.path.join(CSV_FOLDER, f'ListExpert_lote_{i//tamanho_lote+1}_{int(time.time())}.csv')
        parte.to_csv(nome, index=False, encoding='utf-8-sig')
        arquivos.append(nome)
    return arquivos

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        arquivos = request.files.getlist('files[]')
        caminhos = []
        for arquivo in arquivos:
            if not arquivo.filename.lower().endswith('.docx'):
                continue
            caminho = os.path.join(UPLOAD_FOLDER, arquivo.filename)
            arquivo.save(caminho)
            caminhos.append(caminho)
        contatos = []
        for caminho in caminhos:
            contatos.extend(processar_arquivo(caminho))
        # Normaliza antes de deduplicar
        for contato in contatos:
            for k, v in contato.items():
                if isinstance(v, str):
                    contato[k] = v.strip().lower()
        df = pd.DataFrame(contatos)
        # Remove duplicados por email e telefone
        df = df.drop_duplicates(subset=['Email', 'Telefone'])
        arquivos_csv = salvar_csv_lotes_df(df, tamanho_lote=100)
        zip_name = os.path.join(CSV_FOLDER, f'ListExpert_lotes_{int(time.time())}.zip')
        with zipfile.ZipFile(zip_name, 'w') as zipf:
            for arq in arquivos_csv:
                zipf.write(arq, os.path.basename(arq))
        for caminho in caminhos:
            try:
                os.remove(caminho)
            except Exception:
                pass
        return send_file(zip_name, as_attachment=True)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
