# Manual de Integração de Módulos

Este manual define o padrão oficial para adicionar novos módulos ao Core Digital Aragão sem comprometer o núcleo.

## 1. Estrutura padrão

Crie a pasta:

```bash
app/modules/novo_modulo/
├── __init__.py
├── routes.py
├── services.py
└── templates/modules/novo_modulo/
```

## 2. Blueprint do módulo

Exemplo mínimo:

```python
from flask import Blueprint, render_template

bp = Blueprint(
    'novo_modulo',
    __name__,
    url_prefix='/modulos/novo_modulo'
)

@bp.route('/')
def index():
    return render_template('modules/novo_modulo/index.html')
```

## 3. Registro na engine

No `app/modules/__init__.py`, adicione o slug:

```python
AVAILABLE_MODULES = {
    'financeiro': 'app.modules.financeiro.routes:bp',
    'novo_modulo': 'app.modules.novo_modulo.routes:bp',
}
```

## 4. Cadastro no banco

Cadastre o módulo na área admin ou via seed com os campos:

- name
- slug
- description
- route_prefix
- icon
- module_type
- is_public
- is_active
- show_in_public
- sort_order

## 5. Regras obrigatórias

- O módulo não pode alterar o `create_app()` diretamente.
- O módulo não pode depender da lógica interna do Core.
- O módulo deve falhar sozinho, sem derrubar o sistema.
- O módulo deve usar seu próprio namespace de rotas.
- O módulo deve respeitar a base visual do Core e pode personalizar a parte interna.

## 6. Checklist oficial

1. criar pasta do módulo
2. criar `routes.py`
3. criar templates
4. registrar o slug em `AVAILABLE_MODULES`
5. cadastrar no banco
6. ativar no admin
7. testar acesso em `/modulos/<slug>`

## 7. Desativação segura

Para remover da vitrine sem quebrar nada:

- desative `show_in_public`
- ou desative `is_active`

Não apague arquivos sem antes remover o registro do banco.
