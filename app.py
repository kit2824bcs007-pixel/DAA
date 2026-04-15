# ============================================
# app.py
# Flask Backend — Binary Search DAA Project
# ============================================

from flask import Flask, render_template, request, jsonify
from binary_search import binary_search, compute_steps

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    data   = request.get_json()
    raw    = [x for x in data['array'].split() if x.strip() != '']
    arr    = sorted(list(set(map(int, raw))))
    target = int(data['target'])
    steps  = compute_steps(arr, target)
    result = binary_search(arr, target)

    return jsonify({
        'array'  : arr,
        'target' : target,
        'steps'  : steps,
        'result' : result
    })

if __name__ == '__main__':
    app.run(debug=True)