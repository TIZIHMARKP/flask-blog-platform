from flask import Blueprint, render_template, request
from data.posts import posts

search_bp = Blueprint('search', __name__, url_prefix='/search')

@search_bp.route('/')
def search_posts():

    query = request.args.get('q', '').strip()

    if not query:
        return render_template('search.html', query='', results=[])

    query_lower = query.lower()

    results = []
    for post in posts:
        if query_lower in post['title'].lower() or query_lower in post['content'].lower():
            results.append(post)

    return render_template('search.html', query=query, results=results)

