from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.extensions import db
from app.models import AdminUser, ModuleRegistry

bp = Blueprint('admin', __name__)


@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin.dashboard'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        user = AdminUser.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            flash('Login realizado com sucesso.', 'success')
            return redirect(url_for('admin.dashboard'))

        flash('Credenciais inválidas.', 'danger')

    return render_template('admin/login.html')


@bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sessão encerrada.', 'info')
    return redirect(url_for('public.home'))


@bp.route('/admin')
@login_required
def dashboard():
    modules = ModuleRegistry.query.order_by(ModuleRegistry.sort_order.asc(), ModuleRegistry.name.asc()).all()
    stats = {
        'modules_total': len(modules),
        'modules_active': sum(1 for m in modules if m.is_active),
        'modules_public': sum(1 for m in modules if m.is_public and m.show_in_public),
        'module_saas': sum(1 for m in modules if m.module_type == 'saas'),
    }
    return render_template('admin/dashboard.html', modules=modules, stats=stats)


@bp.route('/admin/modules')
@login_required
def modules():
    modules = ModuleRegistry.query.order_by(ModuleRegistry.sort_order.asc(), ModuleRegistry.name.asc()).all()
    return render_template('admin/modules.html', modules=modules)


@bp.route('/admin/modules/new', methods=['GET', 'POST'])
@login_required
def module_create():
    if request.method == 'POST':
        slug = request.form.get('slug', '').strip().lower().replace(' ', '_').replace('-', '_')
        module = ModuleRegistry(
            name=request.form.get('name', '').strip(),
            slug=slug,
            description=request.form.get('description', '').strip(),
            route_prefix=f"/modulos/{slug}",
            icon=request.form.get('icon', 'grid').strip() or 'grid',
            module_type=request.form.get('module_type', 'saas').strip(),
            is_public=bool(request.form.get('is_public')),
            is_active=bool(request.form.get('is_active')),
            show_in_public=bool(request.form.get('show_in_public')),
            sort_order=int(request.form.get('sort_order') or 0),
        )
        db.session.add(module)
        db.session.commit()
        flash('Módulo cadastrado. Se ele não existir no código ainda, não será carregado, mas já ficará registrado no Core.', 'success')
        return redirect(url_for('admin.modules'))

    return render_template('admin/module_form.html', module=None)


@bp.route('/admin/modules/<int:module_id>/edit', methods=['GET', 'POST'])
@login_required
def module_edit(module_id):
    module = ModuleRegistry.query.get_or_404(module_id)

    if request.method == 'POST':
        module.name = request.form.get('name', '').strip()
        module.description = request.form.get('description', '').strip()
        module.icon = request.form.get('icon', 'grid').strip() or 'grid'
        module.module_type = request.form.get('module_type', 'saas').strip()
        module.is_public = bool(request.form.get('is_public'))
        module.is_active = bool(request.form.get('is_active'))
        module.show_in_public = bool(request.form.get('show_in_public'))
        module.sort_order = int(request.form.get('sort_order') or 0)
        db.session.commit()
        flash('Módulo atualizado.', 'success')
        return redirect(url_for('admin.modules'))

    return render_template('admin/module_form.html', module=module)


@bp.route('/admin/modules/<int:module_id>/toggle')
@login_required
def module_toggle(module_id):
    module = ModuleRegistry.query.get_or_404(module_id)
    module.is_active = not module.is_active
    db.session.commit()
    flash('Status do módulo alterado.', 'success')
    return redirect(url_for('admin.modules'))
