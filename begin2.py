import os
from http import HTTPStatus
from dashscope import Application
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量
load_dotenv()

# 从环境变量获取 API Key 和 App ID
API_KEY = os.getenv("ALIYUN_API_KEY")
APP_ID = os.getenv("ALIYUN_APP_ID")

# 检查是否成功获取 API Key 和 App ID
if not API_KEY or API_KEY == "your_api_key_here":
    raise ValueError("请正确配置API密钥。")

if not APP_ID or APP_ID == "your_app_id_here":
    raise ValueError("请正确配置App ID。")

# 调用 API
response = Application.call(
    api_key=API_KEY,
    app_id=APP_ID,
    prompt='用一句话介绍一下你自己')

if response.status_code != HTTPStatus.OK:
    print(f'request_id={response.request_id}')
    print(f'code={response.status_code}')
    print(f'message={response.message}')
    print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
else:
    print(response.output.text)