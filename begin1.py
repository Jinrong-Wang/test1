import os
import requests
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量
load_dotenv()

# 1. 从环境变量获取关键参数
API_KEY = os.getenv("SILICONFLOW_API_KEY")
MODEL_NAME = os.getenv("SILICONFLOW_MODEL_NAME")
API_URL = os.getenv("SILICONFLOW_API_URL")

# 检查是否成功获取API密钥
if not API_KEY or API_KEY == "your_api_key_here":
    raise ValueError("请正确配置API密钥。")

# 2. 构建请求头 (Headers)
headers = {
    "Authorization": f"Bearer {API_KEY}",  # 认证方式，通常是 Bearer + API_KEY
    "Content-Type": "application/json"     # 声明我们发送的数据格式是JSON
}

# 3. 构建请求数据 (Body/Payload)
data = {
    "model": MODEL_NAME,
    "messages": [
        {"role": "user", "content": "What opportunities and challenges will the Chinese large model industry face in 2025?"}  # 这是我们发送给AI的提示词
    ],
    "temperature": 0.7  # 控制生成文本的随机性（0.0-2.0）
}

# 4. 发送POST请求
try:
    response = requests.post(url=API_URL, headers=headers, json=data)
    # 使用 `json=` 参数，requests会自动将Python字典转换为JSON字符串

    # 5. 检查请求是否成功 (HTTP状态码为200表示成功)
    response.raise_for_status()  # 如果请求失败（如4xx或5xx错误），这一行会抛出异常

    # 6. 解析返回的JSON数据
    result_json = response.json()

    # 7. 从复杂的JSON结果中提取我们需要的部分并打印
    # 返回结果中，回复内容在 ['choices'][0]['message']['content']
    ai_response = result_json['choices'][0]['message']['content']
    print("AI 回复：")
    print(ai_response)

# 异常处理
except requests.exceptions.RequestException as e:
    # 处理可能发生的网络错误、认证错误等问题
    print(f"请求出错: {e}")
    # 打印更详细的错误信息（如果API有返回）
    if response.text:
        print(f"错误详情: {response.text}")