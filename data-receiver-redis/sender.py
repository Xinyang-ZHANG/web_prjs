import requests
import json
import time
import random


def send_json_data(server_url, data):
    """
    发送JSON数据到服务器

    Args:
        server_url (str): 服务器地址
        data (dict): 要发送的JSON数据
    """
    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(f"{server_url}/api/data", json=data, headers=headers)

        if response.status_code == 200:
            print("数据发送成功")
            print("响应:", response.json())
        else:
            print(f"数据发送失败，状态码: {response.status_code}")
            print("响应:", response.text)
    except Exception as e:
        print(f"请求发生错误: {str(e)}")


if __name__ == "__main__":
    # 服务器地址
    SERVER_URL = "http://1.2.3.4"  # 替换为你的服务器地址

    # 示例：发送多条数据
    for i in range(5):
        # 生成示例数据
        sample_data = {
            "id": i + 1,
            "timestamp": time.time(),
            "message": f"这是第 {i + 1} 条测试数据",
            "random_value": random.randint(1, 100),
            "source": "Python客户端"
        }

        print(f"发送第 {i + 1} 条数据...")
        send_json_data(SERVER_URL, sample_data)

        # 等待一段时间再发送下一条
        time.sleep(2)