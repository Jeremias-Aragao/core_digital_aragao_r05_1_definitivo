from flask import Blueprint, render_template
from app.models import ModuleRegistry, CoreSetting

bp = Blueprint('public', __name__)


def get_setting(key: str, default: str = '') -> str:
    setting = CoreSetting.query.filter_by(key=key).first()
    return setting.value if setting else default


@bp.route('/')
def home():
    modules = ModuleRegistry.query.filter_by(is_active=True, is_public=True, show_in_public=True)\
        .order_by(ModuleRegistry.sort_order.asc(), ModuleRegistry.name.asc()).all()
    return render_template(
        'public/home.html',
        modules=modules,
        hero_title=get_setting('hero_title'),
        hero_subtitle=get_setting('hero_subtitle'),
        whatsapp_url=get_setting('whatsapp_url', '#'),
    )


@bp.route('/sobre')
def about():
    return render_template('public/about.html')


@bp.route('/solucoes')
def solutions():
    modules = ModuleRegistry.query.filter_by(is_active=True, is_public=True, show_in_public=True)\
        .order_by(ModuleRegistry.sort_order.asc(), ModuleRegistry.name.asc()).all()
    return render_template('public/solutions.html', modules=modules)


@bp.route('/planos')
def plans():
    return render_template('public/plans.html')


@bp.route('/contato')
def contact():
    return render_template('public/contact.html')
