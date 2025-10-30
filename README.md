🚀 ListExpert
ListExpert é um aplicativo web moderno, seguro e open source para extração automatizada de contatos, franquias ou clientes a partir de múltiplos arquivos .docx. Com interface drag & drop super elegante, o app deduplica dados por e-mail e telefone e exporta os resultados em lotes de 100 contatos, tudo pronto para download em um arquivo ZIP.

✨ Funcionalidades
Drag & Drop Upload — basta arrastar seus arquivos .docx ou clicar para selecionar e enviar.

Extração Multiarquivo — suporte a múltiplos arquivos para processamento simultâneo.

Deduplicação Avançada — registros únicos por e-mail e telefone.

Exportação em Lotes — CSVs com até 100 contatos, entregues via ZIP.

Interface Responsiva — profissional, pronta para desktop e mobile.

Segurança SecDevOps — arquitetura segura, sem vazamento de dados temporários, MIT License.

🖼️ Preview
![Demo ListExpert](

📁 Estrutura do Projeto
text
listexpert/
│
├── app.py                # Backend Flask principal
├── processador.py        # Lógica de extração e tratamento de contatos
├── requirements.txt      # Dependências do projeto
│
├── contatos_csvs/        # Pasta dos CSVs/ZIPs gerados
├── uploads/              # Pasta temporária para uploads recebidos
│
├── templates/
│   └── index.html        # Interface elegante drag & drop
│
├── docs/
│   ├── screenshot.png    # Screenshots e banner do app
│   └── banner.png        # Banner visual/logo opcional
│
├── .gitignore            # Exclusões para Git
├── LICENSE               # MIT License
└── README.md             # Este arquivo
⚙️ Instalação Rápida
bash
git clone https://github.com/pablonoliveira/listexpert.git
cd listexpert
pip install -r requirements.txt
python app.py
Acesse (http://localhost:5000) e use a interface!

🛡️ Segurança e Boas Práticas
Upload seguro e restrito: apenas .docx

Limpeza automática dos arquivos temporários de upload

Lotes CSV e ZIP salvos em pasta separada

Sem exposição de dados sensíveis no backend/web

Licença MIT para máximo uso e disseminação

👨‍💻 Tecnologias
Flask (Backend)

Pandas (Processamento de dados)

HTML5, CSS3, Javascript (Frontend)

Python 3.8+

🤝 Contribuindo
Pull requests e feedbacks são bem-vindos!
Para colaborar, consulte o CONTRIBUTING.md (se existir).

📄 Licença
Distribuído sob a licença MIT. Sinta-se livre para usar, modificar e compartilhar!

<p align="center"> Desenvolvido por <b>Pablo Oliveira</b> - SECDEVOPS 2025<br> <a href="mailto:pabloliveir@gmail.com">Contato</a> | <a href="https://linkedin.com/in/pablonoliveira">LinkedIn</a> </p>