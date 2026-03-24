# Core Digital Aragão R05.1 Definitivo

Base arquitetural definitiva do Core Digital Aragão com:

- área pública premium
- área administrativa separada
- engine de módulos plugáveis
- carregamento seguro de módulos ativos
- módulo exemplo (`financeiro`)
- manual de integração de novos módulos
- manual pessoal de evolução do sistema

## Estrutura principal

```bash
core_digital_aragao_r05_1_definitivo/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── core/
│   ├── public/
│   ├── admin/
│   ├── modules/
│   │   └── financeiro/
│   ├── templates/
│   └── static/
├── instance/
├── app.py
├── wsgi.py
├── requirements.txt
├── Procfile
├── render.yaml
├── MANUAL_INTEGRACAO_MODULOS.md
└── MANUAL_PESSOAL_CORE.md
```

## Login admin padrão

- E-mail: `admin@digitalaragao.com`
- Senha: `123456`

Altere após subir o projeto.

## Como rodar localmente

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# ou venv\Scripts\activate no Windows
pip install -r requirements.txt
python app.py
```

Abra:

```bash
http://127.0.0.1:5000
```

## Como funciona a engine de módulos

Os módulos são registrados na tabela `module_registry`.
A aplicação tenta carregar apenas os módulos marcados como `is_active=True`.
Se um módulo falhar no carregamento, o Core continua ativo e registra o erro no console.

## URLs importantes

- `/` → home pública
- `/solucoes` → catálogo público de módulos
- `/login` → login administrativo
- `/admin` → dashboard admin
- `/admin/modules` → gerenciador de módulos
- `/modulos/financeiro` → módulo exemplo

## Próximo passo sugerido

Transformar o módulo `financeiro` em produto SaaS real com:

- cadastro de clientes
- acesso por usuário final
- planos
- assinaturas
- cobranças
