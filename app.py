from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Post
from datetime import datetime

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secretkey'

    db.init_app(app)

    @app.before_request
    def create_tables():
        db.create_all()

    @app.route('/')
    def index():
        posts = Post.query.order_by(Post.created_at.desc()).all()
        return render_template('index.html', posts=posts)

    @app.route('/create', methods=['GET', 'POST'])
    def create_post():
        if request.method == 'POST':
            title = request.form['title']
            content = request.form['content']
            author = request.form['author']
            new_post = Post(title=title, content=content, author=author)
            db.session.add(new_post)
            db.session.commit()
            flash('Post created successfully!', 'success')
            return redirect(url_for('index'))
        return render_template('create_post.html')

    @app.route('/edit/<int:id>', methods=['GET', 'POST'])
    def edit_post(id):
        post = Post.query.get_or_404(id)
        if request.method == 'POST':
            post.title = request.form['title']
            post.content = request.form['content']
            post.author = request.form['author']
            db.session.commit()
            flash('Post updated successfully!', 'info')
            return redirect(url_for('index'))
        return render_template('edit_post.html', post=post)

    @app.route('/delete/<int:id>')
    def delete_post(id):
        post = Post.query.get_or_404(id)
        db.session.delete(post)
        db.session.commit()
        flash('Post deleted successfully!', 'warning')
        return redirect(url_for('index'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
