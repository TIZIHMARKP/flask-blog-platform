from flask import Flask, render_template
from routes.blog_routes import blog_bp
from routes.search_routes import search_bp

app = Flask(__name__, template_folder='templates', static_folder='static', static_url_path='/')

app.register_blueprint(blog_bp)
app.register_blueprint(search_bp)

@app.route('/')
def index():
    return render_template('index.html')

@app.errorhandler(404)
def page404(e):
    return render_template('404.html')


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8082, debug=True)

