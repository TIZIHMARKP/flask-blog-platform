from flask import Blueprint, render_template, abort
from data.posts import posts

blog_bp = Blueprint('blog', __name__, url_prefix='/blog')

@blog_bp.route('/')
def blog_home():
    return render_template('blog.html', posts=posts)

@blog_bp.route('/category/<category_name>')
def category_posts(category_name):
    
    category_lower = category_name.lower()  # converting each category name to lowercase from the url
    filtered_posts = []

    for post in posts:
        post_category_lower = post['category'].lower()  

        if post_category_lower == category_lower:
            filtered_posts.append(post)

    if len(filtered_posts) == 0:  # No post found
        abort(404, description=f"Category '{category_name}' not found")

    category_title = category_name.title() # Displaying each category name using title()

    return render_template('category.html', posts=filtered_posts, category = category_title)


# ====== Individual Post route =========== 
@blog_bp.route('/post/<int:post_id>')
def post_detail(post_id):

    post = None
    for p in posts:
        if p['id'] == post_id:
            post = p
            break

    if post is None:  # NO post found
        abort(404, description=f"Post with ID {post_id} not found")

    return render_template('post.html', post=post)




