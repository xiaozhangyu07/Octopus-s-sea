from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# 用于存储文章（内存演示用，关闭程序会清空）
posts = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # 获取用户输入
        title = request.form['title']
        content = request.form['content']
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # 可以扩展上传图片功能，例如 request.files['image']
        posts.insert(0, {'title': title, 'content': content, 'time': now})
        return redirect(url_for('index'))
    return render_template('index.html', posts=posts)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
