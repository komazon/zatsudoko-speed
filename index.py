import flask
import requests
import json
import random
import time
from decimal import Decimal, ROUND_DOWN
from datetime import datetime
def to_unixtime(iso_str: str) -> float:
    return datetime.fromisoformat(iso_str).timestamp()
app = flask.Flask(__name__)

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

@app.route('/api/kaso', methods=['GET'])
def index():
    request_data = requests.get('https://api.scratch.mit.edu/studios/52035405/comments/?limit=25')
    #com_60に60秒以内のコメント数を入れる
    # 1. 現在時刻のUNIXTIMEと、60秒前の基準値（しきい値）を計算
    now_unix = time.time()
    threshold = now_unix - 60

# 2. 過去60秒以内のデータの個数をカウント
    recent_count = sum(
        1 for item in request_data.json() if to_unixtime(item['datetime_modified']) > threshold
    )
    if recent_count <61:
        recent_count = recent_count / 60
        recent_count = Decimal(str(recent_count)).quantize(Decimal("0.01"), rounding=ROUND_DOWN)
    else:
        recent_count = 60
    wait_time = 1 + abs(random.gauss(0, 0.12))
    time.sleep(wait_time)
    
    return flask.jsonify({"count": recent_count})

@app.route('/index/', methods=['GET'])
def index_page():
    return flask.render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)