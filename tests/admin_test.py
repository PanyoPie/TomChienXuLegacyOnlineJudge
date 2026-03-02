from flask import Flask, Blueprint
from flask_admin import Admin
from flask_admin.base import BaseView, expose

app = Flask(__name__)

# Step 1: Define a uniquely named Blueprint
admin_bp = Blueprint('admin_bp', __name__, url_prefix='/admin')

# Step 2: Initialize Flask-Admin
admin = Admin(name="My Admin Panel", template_mode="bootstrap4", url='/admin')

# Step 3: Define Custom Views
class DashboardView(BaseView):
    @expose('/')
    def index(self):
        return self.render('index.html')

class ReportsView(BaseView):
    @expose('/')
    def index(self):
        return self.render('reports.html')

# Step 4: Add Views to Flask-Admin
admin.add_view(DashboardView(name='Dashboard', endpoint='dashboard', url='/dashboard'))
admin.add_view(ReportsView(name='Reports', endpoint='reports', url='/reports'))

# Step 5: Attach Flask-Admin Views to the Blueprint
def register_admin_to_blueprint(app, blueprint, admin_instance):
    for view in admin_instance._views:
        # Register each view manually under the blueprint
        blueprint.add_url_rule(view.url, view.endpoint, view._handle_view)
    app.register_blueprint(blueprint)

# Step 6: Register the Blueprint
register_admin_to_blueprint(app, admin_bp, admin)

if __name__ == '__main__':
    app.run(debug=True)
