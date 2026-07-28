from flask import Blueprint, render_template, abort
from data.posts import posts

blog_bp = Blueprint('blog', __name__, url_prefix='/blog')

@blog_bp.route('/')
def blog_home():
    return render_template('blog.html', posts=posts)

@blog_bp.route('/category/<category_name>')
def category_posts(category_name):

    category_lower = category_name.lower()
    filtered_posts = []

    for post in posts:
        post_category_lower = post['category'].lower()

        if post_category_lower == category_lower:
            filtered_posts.append(post)

    if len(filtered_posts) == 0:
        abort(404, description=f"Category '{category_name}' not found")

    category_title = category_name.title()

    return render_template('category.html', posts=filtered_posts, category = category_title)



