# Sample Flask post-creation route from report Section 4.6.
# This is an excerpt. It depends on app, login_required, request,
# jsonify, save_image, Post, db, current_user and notify_followers
# being defined elsewhere in a complete application.

@app.route('/api/posts', methods=['POST'])
@login_required
def create_post():
    content = request.form.get('content', '').strip()
    if not content:
        return jsonify(error='Post cannot be empty'), 400

    image_url = save_image(request.files.get('image'))
    post = Post(
        user_id=current_user.id,
        content=content,
        image_url=image_url
    )
    db.session.add(post)
    db.session.commit()
    notify_followers(current_user.id, post.id)
    return jsonify(post.to_dict()), 201
