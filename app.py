from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ---------- 数据库模型：文章表 ----------
class Article(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    create_time = db.Column(db.DateTime, default=datetime.now)

# ---------- 创建数据库（首次运行自动执行） ----------
with app.app_context():
    db.create_all()

# ---------- 首页：显示所有文章 ----------
@app.route('/')
def index():
    articles = Article.query.order_by(Article.id.desc()).all()
    return render_template('index.html', articles=articles)

# ---------- 新增文章 ----------
@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    content = request.form.get('content')
    if title and content:
        new_article = Article(title=title, content=content)
        db.session.add(new_article)
        db.session.commit()
    return redirect(url_for('index'))

# ---------- 删除文章 ----------
@app.route('/delete/<int:article_id>')
def delete(article_id):
    article = Article.query.get(article_id)
    if article:
        db.session.delete(article)
        db.session.commit()
    return redirect(url_for('index'))

# ---------- 搜索文章（面试加分项） ----------
@app.route('/search')
def search():
    keyword = request.args.get('keyword', '')
    articles = Article.query.filter(Article.title.contains(keyword) | Article.content.contains(keyword)).all()
    return render_template('index.html', articles=articles, keyword=keyword)

if __name__ == '__main__':
    app.run(debug=True, port=5000)