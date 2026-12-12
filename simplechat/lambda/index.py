# lambda/index.py
import json
import os
import boto3
import re  # 正規表現モジュールをインポート
from botocore.exceptions import ClientError
from urllib.request import Request, urlopen # Gemini用URLリクエストのため追加

# Lambda コンテキストからリージョンを抽出する関数
def extract_region_from_arn(arn):
    # ARN 形式: arn:aws:lambda:region:account-id:function:function-name
    match = re.search('arn:aws:lambda:([^:]+):', arn)
    if match:
        return match.group(1)
    return "us-east-1"  # デフォルト値

# グローバル変数としてクライアントを初期化（初期値）
# bedrock_client = None
gemini_api_key = None

# モデルID
# MODEL_ID = os.environ.get("MODEL_ID", "us.amazon.nova-lite-v1:0")
MODEL_ID = os.environ.get("MODEL_ID", "gemini-3.5-flash-lite")
# 1 回のリクエストで受け付ける量の上限（Bedrock の料金が増えすぎないようにする）
MAX_MESSAGE_CHARS = 4000     # 1 つのメッセージの文字数
MAX_HISTORY_MESSAGES = 20    # モデルに送る会話の履歴の数（古いものから捨てる）

# 画面に返す HTTP ヘッダー（CORS）
RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
    "Access-Control-Allow-Methods": "OPTIONS,POST"
}


# リクエストの内容に誤りがあるときに使う例外（400 を返す）
class BadRequest(Exception):
    pass


def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body)
    }


# リクエストボディを確かめ、メッセージと会話履歴を取り出す
def parse_request(event):
    try:
        body = json.loads(event.get('body') or '')
    except json.JSONDecodeError:
        raise BadRequest("request body must be JSON")
    if not isinstance(body, dict):
        raise BadRequest("request body must be a JSON object")

    message = body.get('message')
    if not isinstance(message, str) or not message.strip():
        raise BadRequest("message must be a non-empty string")
    if len(message) > MAX_MESSAGE_CHARS:
        raise BadRequest(f"message must be at most {MAX_MESSAGE_CHARS} characters")

    conversation_history = body.get('conversationHistory', [])
    if not isinstance(conversation_history, list):
        raise BadRequest("conversationHistory must be a list")
    for msg in conversation_history:
        if (not isinstance(msg, dict)
                or msg.get("role") not in ("user", "assistant")
                or not isinstance(msg.get("content"), str)
                or len(msg["content"]) > MAX_MESSAGE_CHARS):
            raise BadRequest("conversationHistory has an invalid message")

    # 新しいほうから MAX_HISTORY_MESSAGES 件だけ使う。
    # 会話はユーザーの発言から始める必要があるので、先頭の assistant は捨てる
    history = conversation_history[-MAX_HISTORY_MESSAGES:]
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


def lambda_handler(event, context):
    try:
        # Bedrock クライアントの初期化は、Gemini API を使う場合は不要なのでコメントアウト
        # # コンテキストから実行リージョンを取得し、クライアントを初期化
        # global bedrock_client
        # if bedrock_client is None:
        #     region = extract_region_from_arn(context.invoked_function_arn)
        #     bedrock_client = boto3.client('bedrock-runtime', region_name=region)
        #     print(f"Initialized Bedrock client in region: {region}")

        # # event には、ログインのトークン（Authorization ヘッダー）やメールアドレスが
        # # 含まれるため、ログにはそのまま書かない

        global gemini_api_key

        if gemini_api_key is None:
            gemini_api_key = boto3.client("secretsmanager").get_secret_value(
                SecretId=os.environ["GEMINI_API_KEY_SECRET_ARN"]
            )["SecretString"]

        # リクエストボディの解析
        message, conversation_history = parse_request(event)

        print("Processing message:", message)
        print("Using model:", MODEL_ID)

        # # 会話履歴を使用
        messages = conversation_history.copy()

        # # ユーザーメッセージを追加
        messages.append({
            "role": "user",
            "content": message
        })

        # Gemini用の会話履歴を構築
        # messages = conversation_history.copy()
        gemini_contents = []

        for msg in messages:
            if msg["role"] == "user":
                gemini_role = "user"
            else:
                gemini_role = "model"

            gemini_contents.append({
                "role": gemini_role,
                "parts": [{"text": msg["content"]}],
            })


        # # Nova Liteモデル用のリクエストペイロードを構築
        # # 会話履歴を含める
        # bedrock_messages = []
        # for msg in messages:
        #     if msg["role"] == "user":
        #         bedrock_messages.append({
        #             "role": "user",
        #             "content": [{"text": msg["content"]}]
        #         })
        #     elif msg["role"] == "assistant":
        #         bedrock_messages.append({
        #             "role": "assistant",
        #             "content": [{"text": msg["content"]}]
        #         })

        # # invoke_model用のリクエストペイロード
        # request_payload = {
        #     "messages": bedrock_messages,
        #     "inferenceConfig": {
        #         "maxTokens": 512,
        #         "stopSequences": [],
        #         "temperature": 0.7,
        #         "topP": 0.9
        #     }
        # }

        # Gemini用のリクエストペイロード
        request_payload = {
            "contents": gemini_contents,
            "generationConfig": {
                # Greenで長い回答が1回で完結するか確認するため、出力上限を上げる
                "maxOutputTokens": 1024,
                "temperature": 0.7,
                "topP": 0.9
            },
        }


        # ensure_ascii=False：日本語を \uXXXX ではなく、読める文字のままログに書く
        # print("Calling Bedrock invoke_model API with payload:", json.dumps(request_payload, ensure_ascii=False))

        # # invoke_model APIを呼び出し　→ ここをurlリクエストベースに変える。
        # response = bedrock_client.invoke_model(
        #     modelId=MODEL_ID,
        #     body=json.dumps(request_payload),
        #     contentType="application/json"
        # )

        # Gemini用にurlリクエストベースに変更
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{MODEL_ID}:generateContent"
        )
        request = Request(
            url,
            data=json.dumps(request_payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": gemini_api_key,
            },
            method="POST",
        )

        with urlopen(request, timeout=25) as response:
            response_body = json.loads(response.read().decode("utf-8"))


        usage = response_body.get("usageMetadata", {})
        print(
            "Gemini token usage:",
            f"input={usage.get('promptTokenCount')}",
            f"output={usage.get('candidatesTokenCount')}",
            f"total={usage.get('totalTokenCount')}",
        )

        # レスポンスを解析
        # response_body = json.loads(response['body'].read())
        # print("Bedrock response:", json.dumps(response_body, default=str, ensure_ascii=False))

        # # 応答の検証
        # if not response_body.get('output') or not response_body['output'].get('message') or not response_body['output']['message'].get('content'):
        #     raise Exception("No response content from the model")

        # # アシスタントの応答を取得
        # assistant_response = response_body['output']['message']['content'][0]['text']

        # Gemini用に応答を取得
        candidates = response_body.get("candidates", [])
        if not candidates:
            raise Exception("No response candidates from Gemini")

        # assistant_response = candidates[0]["content"]["parts"][0]["text"]

        candidate = candidates[0]
        parts = candidate["content"].get("parts", [])
        assistant_response = "".join(
            part.get("text", "") for part in parts
        )

        print("Gemini finish reason:", candidate.get("finishReason"))

        # アシスタントの応答を会話履歴に追加
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # 成功レスポンスの返却
        return make_response(200, {
            "success": True,
            "response": assistant_response,
            "conversationHistory": messages
        })

    except BadRequest as error:
        print("Bad request:", str(error))
        return make_response(400, {
            "success": False,
            "error": str(error)
        })

    except Exception as error:
        # 詳しい内容はログにだけ書く（ロールの ARN などを画面に返さない）
        print("Error:", str(error))
        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })
