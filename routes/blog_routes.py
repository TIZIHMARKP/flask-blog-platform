from flask import Blueprint, render_template
from data.posts import posts

blog_bp = Blueprint('blog', __name__, url_prefix='/blog')

@blog_bp.route('/')
def blog_home():
    return render_template('blog.html', posts=posts)


