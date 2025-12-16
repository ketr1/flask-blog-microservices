from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import sys

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:1234@localhost:5433/blog_db'
app.config['JSON_AS_ASCII'] = False
db = SQLAlchemy(app)

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')


class User(db.Model):
    __tablename__ = 'users'
    __table_args__ = {'schema': 'public'}
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)


class Post(db.Model):
    __tablename__ = 'posts'
    __table_args__ = {'schema': 'public'}
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('public.users.id'))


with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return "✅ Post Service is running!"


@app.route('/posts', methods=['GET'])
def get_posts():
    user_id = request.args.get('user_id')
    if user_id:
        posts = Post.query.filter_by(user_id=user_id).all()
    else:
        posts = Post.query.all()

    posts_list = []
    for post in posts:
        user = User.query.get(post.user_id)
        posts_list.append({
            'id': post.id,
            'title': post.title,
            'content': post.content,
            'author': user.username if user else None
        })

    response = jsonify(posts_list)
    response.headers['Content-Type'] = 'application/json; charset=utf-8'
    return response



@app.route('/posts', methods=['POST'])
def add_post():
    data = request.get_json()
    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 400

    new_post = Post(title=data['title'], content=data['content'], user_id=data['user_id'])
    db.session.add(new_post)
    db.session.commit()
    return jsonify({'message': 'Post created successfully!'}), 201


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5002, debug=True)

