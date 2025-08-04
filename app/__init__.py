from flask import Flask
from flask_wtf.csrf import CSRFProtect
import os

csrf = CSRFProtect()

def create_app(test_config=None):
    """Application factory for Flask app."""
    app = Flask(__name__, 
                instance_relative_config=True,
                template_folder='../templates',
                static_folder='../static')
    
    # Default configuration
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY', 'dev'),
        DATABASE=os.path.join(app.instance_path, 'tragedy_looper.sqlite'),
    )
    
    # Production settings
    if os.environ.get('FLASK_ENV') == 'production':
        app.config['DEBUG'] = False
        app.config['TESTING'] = False
    else:
        app.config['DEBUG'] = True

    if test_config is None:
        # Load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # Load the test config if passed in
        app.config.update(test_config)

    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Initialize extensions
    csrf.init_app(app)

    # Register blueprints
    from . import routes
    app.register_blueprint(routes.bp)

    # Exempt API routes from CSRF protection
    csrf.exempt(routes.bp)

    # Add custom static folder for pic directory
    @app.route('/pic/<path:filename>')
    def serve_pic(filename):
        """Serve files from the download/pic directory."""
        from flask import send_from_directory
        pic_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'download', 'pic')
        return send_from_directory(pic_dir, filename)

    @app.route('/health')
    def health_check():
        return {'status': 'healthy'}

    return app 