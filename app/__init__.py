from importlib import import_module
from flask import Flask
from .config import Config
from .extensions import db, login_manager
from .models import AdminUser, ModuleRegistry, CoreSetting
from .modules import AVAILABLE_MODULES


def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    register_core_blueprints(app)

    with app.app_context():
        db.create_all()
        seed_initial_data()
        register_active_modules(app)

    @app.context_processor
    def inject_public_modules():
        modules = ModuleRegistry.query.filter_by(is_active=True, is_public=True, show_in_public=True)\
            .order_by(ModuleRegistry.sort_order.asc(), ModuleRegistry.name.asc()).all()
        settings = {
            s.key: s.value for s in CoreSetting.query.all()
        }
        return {
            'public_modules_menu': modules,
            'core_settings': settings,
        }

    return app


def register_core_blueprints(app: Flask) -> None:
    from .public.routes import bp as public_bp
    from .admin.routes import bp as admin_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp)


def register_active_modules(app: Flask) -> None:
    active_modules = ModuleRegistry.query.filter_by(is_active=True).all()

    for module in active_modules:
        import_path = AVAILABLE_MODULES.get(module.slug)
        if not import_path:
            app.logger.warning('Módulo %s está ativo no banco, mas não existe no código.', module.slug)
            continue

        try:
            module_path, blueprint_name = import_path.split(':')
            mod = import_module(module_path)
            blueprint = getattr(mod, blueprint_name)
            if blueprint.name not in app.blueprints:
                app.register_blueprint(blueprint)
        except Exception as exc:
            app.logger.error('Erro ao carregar módulo %s: %s', module.slug, exc)


def seed_initial_data() -> None:
    if not AdminUser.query.filter_by(email='admin@digitalaragao.com').first():
        admin = AdminUser(name='Administrador', email='admin@digitalaragao.com')
        admin.set_password('123456')
        db.session.add(admin)

    default_settings = {
        'brand_name': 'Core Digital Aragão',
        'hero_title': 'Ecossistema digital modular para apresentar, vender e integrar sistemas reais.',
        'hero_subtitle': 'Uma base pública forte, com administração separada e módulos plugáveis que podem crescer sem quebrar o núcleo.',
        'whatsapp_url': 'https://wa.me/5581999999999',
    }

    for key, value in default_settings.items():
        if not CoreSetting.query.filter_by(key=key).first():
            db.session.add(CoreSetting(key=key, value=value))

    if not ModuleRegistry.query.filter_by(slug='financeiro').first():
        db.session.add(ModuleRegistry(
            name='Controle Financeiro',
            slug='financeiro',
            description='Módulo inicial para organizar finanças pessoais com base preparada para evoluir para SaaS.',
            route_prefix='/modulos/financeiro',
            icon='wallet',
            module_type='saas',
            is_public=True,
            is_active=True,
            show_in_public=True,
            sort_order=1,
        ))

    db.session.commit()
