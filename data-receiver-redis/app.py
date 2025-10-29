from flask import Flask, request, jsonify, render_template
import redis
import json
import os

app = Flask(__name__)

# 连接到Redis
redis_host = os.environ.get('REDIS_HOST', 'localhost')
redis_port = os.environ.get('REDIS_PORT', 6379)
redis_db = os.environ.get('REDIS_DB', 0)
r = redis.Redis(host=redis_host, port=redis_port, db=redis_db, decode_responses=True)

# 存储数据的Redis键名
DATA_KEY = 'json_data'

@app.route('/')
def index():
    """主页面"""
    return render_template('index.html')

@app.route('/api/data', methods=['POST'])
def receive_data():
    """接收客户端发送的JSON数据"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data received'}), 400
        
        # 将数据存储到Redis列表中
        r.rpush(DATA_KEY, json.dumps(data))
        
        return jsonify({'status': 'success', 'message': 'Data received successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/data', methods=['GET'])
def get_data():
    """获取所有存储的JSON数据"""
    try:
        # 从Redis获取所有数据
        data_list = r.lrange(DATA_KEY, 0, -1)
        
        # 解析JSON字符串
        parsed_data = [json.loads(item) for item in data_list]
        
        return jsonify({'data': parsed_data}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clear', methods=['POST'])
def clear_data():
    """清空数据"""
    try:
        r.delete(DATA_KEY)
        return jsonify({'status': 'success', 'message': 'Data cleared successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)