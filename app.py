from flask import Flask, request, render_template
import html

app = Flask(__name__)

@app.route('/')
def index():
    comment = request.args.get('comment', '')
    return render_template('index.html', comment=comment)

@app.route('/safe')
def safe():
    comment = request.args.get('comment', '')
    safe_comment = html.escape(comment)
    return render_template('index.html', comment=safe_comment)

if __name__ == '__main__':
    app.run(debug=True)
