##🚀 ListExpert##
ListExpert é um aplicativo web moderno, seguro e open source para extração automatizada de contatos, franquias ou clientes a partir de múltiplos arquivos .docx. Com interface drag & drop super elegante, o app deduplica dados por e-mail e telefone e exporta os resultados em lotes de 100 contatos padrão Gerenciador de Anúncios da Meta, tudo pronto para download em um arquivo ZIP.

✨ Funcionalidades
- Drag & Drop Upload — basta arrastar seus arquivos .docx ou clicar para selecionar e enviar.
- Extração Multiarquivo — suporte a múltiplos arquivos para processamento simultâneo.
- Deduplicação Avançada — registros únicos por e-mail e telefone.
- Exportação em Lotes — CSVs com até 100 contatos, entregues via ZIP.
- Interface Responsiva — profissional, pronta para desktop e mobile.
- Segurança SecDevOps — arquitetura segura, sem vazamento de dados temporários, MIT License.

##📁 Estrutura do Projeto##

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

##⚙️ Instalação Rápida##
bash
git clone https://github.com/pablonoliveira/listexpert.git
cd listexpert
pip install -r requirements.txt
python app.py
Acesse (http://localhost:5000) e use a interface!

##🛡️ Segurança e Boas Práticas##
- Upload seguro e restrito: apenas .docx
- Limpeza automática dos arquivos temporários de upload
- Lotes CSV e ZIP salvos em pasta separada
- Sem exposição de dados sensíveis no backend/web
- Licença MIT para máximo uso e disseminação

##👨‍💻 Tecnologias##
- Flask (Backend)
- Pandas (Processamento de dados)
- HTML5, CSS3, Javascript (Frontend)
- Python 3.8+

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona NovaFuncionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request


##📄 Licença##
Distribuído sob a licença MIT. Sinta-se livre para usar, modificar e compartilhar!

## 👤 Autor

**Pablo Oliveira**
- GitHub: [@pablonoliveira](https://github.com/pablonoliveira)
- LinkedIn: [Pablo Oliveira](https://linkedin.com/in/pabloliveir)
- Email: pabloliveir@gmail.com

## 🙏 Agradecimentos

- [Flask](https://flask.palletsprojects.com/) — Framework web simples e poderoso para Python.
- [Pandas](https://pandas.pydata.org/) — Biblioteca robusta de análise e manipulação de dados.
- [Python-docx](https://python-docx.readthedocs.io/) — Leitura e extração de textos em arquivos `.docx`.
- [Stack Overflow](https://stackoverflow.com/) & [GitHub Community](https://github.com/) — Por inspirar e solucionar dúvidas em tempo real.
- Todos os colaboradores open source, revisores e testadores que contribuem para um software melhor.
- E a você, usuário ListExpert, que ajuda a evoluir o projeto a cada feedback!

## 📞 Suporte

Para suporte, abra uma [issue](https://github.com/pablonoliveira/ioc_analyzer/issues) no GitHub ou entre em contato via email.

---

**⭐ Se este projeto foi útil, considere dar uma estrela no GitHub!**