# 🎬 Cinema DNL - Sistema de Análise de Vendas

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.8.2-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Sistema web moderno para gerenciar e analisar vendas de ingressos de cinema ao longo de 7 dias, com visualização gráfica e estatísticas detalhadas.

[Demo](#-preview) • [Instalação](#-instalação) • [Uso](#-como-usar) • [Documentação](#-documentação)

</div>

---

## 📸 Preview

Sistema com interface moderna e responsiva, apresentando:
- Dashboard elegante com gradientes animados
- Gráficos interativos de vendas
- Estatísticas em tempo real
- Design glassmorphism profissional

## ✨ Funcionalidades

- ✅ **Cadastro de Filmes** - Adicione múltiplos filmes ao sistema
- 📊 **Registro de Vendas** - Acompanhe vendas diárias (período de 7 dias)
- 📈 **Gráficos Visuais** - Geração automática de gráficos de barras
- 📉 **Estatísticas Detalhadas** - Total geral, médias e rankings
- 🏆 **Análise de Desempenho** - Identifique melhores e piores resultados
- 🎨 **Interface Moderna** - Design responsivo com animações suaves
- 💾 **Armazenamento em Memória** - Dados temporários durante a sessão

## 🚀 Tecnologias

- **Backend**: Flask 3.0.0
- **Visualização**: Matplotlib 3.8.2
- **Frontend**: HTML5, CSS3 (Gradientes, Glassmorphism)
- **Python**: 3.8+

## 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Git (para clonar o repositório)

## 🔧 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/DaniloAgui/cinema-vendas.git
cd cinema-vendas
```

### 2. Crie um ambiente virtual

```bash
python3 -m venv venv
```

### 3. Ative o ambiente virtual

**Linux/Mac:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

## ▶️ Como Usar

### Iniciar o servidor

```bash
python app.py
```

O servidor iniciará em `http://127.0.0.1:5000`

### Fluxo de uso

1. **Acesse** `http://127.0.0.1:5000` no navegador
2. **Clique** em "Cadastrar Filme"
3. **Digite** o nome do filme
4. **Registre** as vendas para cada um dos 7 dias
5. **Visualize** o relatório completo com:
   - Gráfico de vendas por filme
   - Total geral de ingressos vendidos
   - Média por filme e média diária
   - Ranking de melhor e pior desempenho
   - Lista completa de todos os filmes analisados

## 📁 Estrutura do Projeto

```
cinema-vendas/
├── app.py              # Aplicação Flask principal (rotas e controllers)
├── models.py           # Classes de dados (Filme, Estatisticas)
├── core.py             # Funções de processamento (gráficos, cálculos)
├── requirements.txt    # Dependências do projeto
├── README.md           # Documentação do projeto
├── templates/          # Templates HTML
│   ├── index.html      # Página inicial
│   ├── cadastro.html   # Formulário de cadastro
│   ├── vendas.html     # Registro de vendas diárias
│   └── resultado.html  # Relatório final
├── static/             # Arquivos estáticos
│   ├── style.css       # Estilos CSS modernos
│   └── grafico.png     # Gráfico gerado (criado automaticamente)
└── venv/               # Ambiente virtual (não versionado)
```

## 📚 Documentação da API

### Rotas

| Rota | Método | Descrição |
|------|--------|-----------|
| `/` | GET | Página inicial do sistema |
| `/cadastro` | GET/POST | Formulário de cadastro de filme |
| `/vendas/<id>` | GET/POST | Registro de vendas diárias |
| `/resultado` | GET | Relatório final com estatísticas |

### Classes Principais

#### `Filme`
```python
class Filme:
    def __init__(self, nome)
    def registrar_vendas(self, vendas_por_dia)
```

#### `Estatisticas`
```python
class Estatisticas:
    def __init__(self, filmes)
    # Atributos: total_geral, media_por_filme, melhor, pior, media_diaria
```

## 🎨 Design

O sistema utiliza design moderno com:
- **Glassmorphism**: Efeito de vidro fosco
- **Gradientes Animados**: Transições suaves de cor
- **Micro-interações**: Animações ao hover e clique
- **Responsividade**: Funciona em desktop e mobile
- **Palette de Cores**: Azul marinho (#1e3c72) + Roxo (#7e22ce)

## 🔄 Melhorias Futuras

- [ ] Persistência de dados com SQLite/PostgreSQL
- [ ] Exportação de relatórios em PDF
- [ ] Gráficos interativos com Chart.js
- [ ] Comparação entre diferentes períodos
- [ ] Sistema de autenticação
- [ ] API REST para integração
- [ ] Dashboard com múltiplas métricas
- [ ] Filtros avançados de busca

## 🐛 Problemas Conhecidos

- Os dados são armazenados apenas em memória (reiniciar o servidor apaga os dados)
- Para uso em produção, é necessário configurar um servidor WSGI

## 🤝 Contribuindo

Contribuições são bem-vindas! Siga os passos:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

Desenvolvido com ❤️ por [Danilo]

---

<div align="center">

**⭐ Se gostou do projeto, deixe uma estrela!**

[Reportar Bug](https://github.com/DaniloAgui/cinema-vendas/issues) • [Solicitar Feature](https://github.com/DaniloAgui/cinema-vendas/issues)

</div>