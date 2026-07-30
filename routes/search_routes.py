from flask import Blueprint, render_template, request
from data.posts import posts

search_bp = Blueprint('search', __name__, url_prefix='/search')

# ======= Search Route ========
@search_bp.route('/')
def search_posts():

    query = request.args.get('q', '').strip()  # query parameter from url

    if not query:
        return render_template('search.html', query='', results=[]) # showing an emtpy search page, if no parameter was inputed by the useer

    query_lower = query.lower() # converting the users inputed search category to lower case

    results = [] 
    for post in posts:  # searching through each post in posts.py
        if query_lower in post['title'].lower() or query_lower in post['content'].lower():
            results.append(post)

    return render_template('search.html', query=query, results=results)

