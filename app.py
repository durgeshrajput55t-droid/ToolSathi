from flask import Flask, render_template,send_from_directory, request

app = Flask(__name__)

tools = [
    {"slug": "age-calculator", "name": "Age Calculator", "icon": "🎂"},
    {"slug": "word-counter", "name": "Word Counter", "icon": "📝"},
    {"slug": "password-generator", "name": "Password Generator", "icon": "🔑"},
]

@app.route('/')
def home():
    return render_template('index.html', tools=tools)

@app.route('/tool/<slug>/')
def tool_page(slug):
    tool = next((t for t in tools if t["slug"] == slug), tools[0])
    return render_template('tool.html', tool=tool)
@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory('.', 'sitemap.xml', mimetype='application/xml')

@app.route('/robots.txt')
def robots():
    return send_from_directory('.', 'robots.txt', mimetype='text/plain')
import os, json, urllib.request

@app.route('/ai')
def ai():
    q = request.args.get('q', '')
    key = os.environ.get('GEMINI_API_KEY')
    url = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=' + key
    text = 'You are an expert assistant. Answer in same language as user. Question: ' + q
    data = json.dumps({'contents': [{'parts': [{'text': text}]}]}).encode()
    
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req) as r:
            d = json.load(r)
        return d['candidates'][0]['content']['parts'][0]['text']
    except Exception as e:
        return 'Error: ' + str(e)

if __name__ == '__main__':
    app.run(debug=True)
