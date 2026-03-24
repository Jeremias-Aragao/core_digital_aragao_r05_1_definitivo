from flask import Blueprint, render_template

bp = Blueprint('financeiro', __name__, url_prefix='/modulos/financeiro')


@bp.route('/')
def index():
    metrics = {
        'entradas': 'R$ 4.250,00',
        'saidas': 'R$ 1.730,00',
        'saldo': 'R$ 2.520,00',
    }
    features = [
        'login por usuário',
        'visão de entradas e saídas',
        'base pronta para assinatura',
        'expansão futura para multiusuário',
    ]
    return render_template('modules/financeiro/index.html', metrics=metrics, features=features)
