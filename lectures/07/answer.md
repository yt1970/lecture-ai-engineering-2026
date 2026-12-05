# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "u1Mer6lMGuSn8uVmDR4Z3aDfoFcXQeK8n26nw0UkFbU="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID" = "us.amazon.nova-lite-v1:0"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E9P034L2OD1ZF
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```vscode ➜ /workspaces/lecture-ai-engineering-2026/simplaws logs tail "/aws/lambda/$(terraform output -raw chat_lambda_function_name)" --since 10m \ction_name)" --since 10m \
  --filter-pattern '?"Using model" ?"Bedrock response" ?REPORT'
^[[C2026-12-05T07:54:35.589000+00:00 2026/12/05/[$LATEST]e527c1d3221b49f39660ccc249f40a21 Using model: us.amazon.nova-lite-v1:0
2026-12-05T07:54:36.487000+00:00 2026/12/05/[$LATEST]e527c1d3221b49f39660ccc249f40a21 Bedrock response: {"output": {"message": {"content": [{"text": "明日は、どのような予定や活動を立てていますか？天気予報をチェックしておくと良いですよ。また、必要な準備やタスクがあれば、今日のうちに済ませておくことをおすすめします。何か具体的な質問やアドバイスが必要なことがあれば、教えてくださいね！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 3, "outputTokens": 66, "totalTokens": 69, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T07:54:36.490000+00:00 2026/12/05/[$LATEST]e527c1d3221b49f39660ccc249f40a21 REPORT RequestId: b496e376-6230-4f75-9394-47d61e0473f9        Duration: 2650.80 msBilled Duration: 2980 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 328.87 ms
2026-12-05T07:54:52.308000+00:00 2026/12/05/[$LATEST]e527c1d3221b49f39660ccc249f40a21 Using model: us.amazon.nova-lite-v1:0
2026-12-05T07:54:53.885000+00:00 2026/12/05/[$LATEST]e527c1d3221b49f39660ccc249f40a21 Bedrock response: {"output": {"message": {"content": [{"text": "はい、天気予報はインターネットやスマートフォンの天気アプリ、ニュースサイトなどで簡単に調べることができます。以下の方法で確認できます：\n\n1. **インターネット検索**\n   - Googleなどの検索エンジンで「[あなたの地域] 天気」と検索する。\n   - 例：「東京 天気」\n\n2. **スマートフォンの天気アプリ**\n   - スマートフォンの天気アプリを開く。\n   - アプリによっては現在地の天気だけでなく、詳細な予報や週間予報も確認できます。\n\n3. **ニュースサイト**\n   - 主要なニュースサイト（例：NHK、Yahoo!ニュース、Google News）で天気欄を確認する。\n\n4. **その他の方法**\n   - ラジオやテレビの天気情報番組を視聴する。\n   - SNSや天気情報サービスのボイスアシスタント（例：Google Assistant、Siri、Alexa）を使って尋ねる。\n\nこれらの方法を使って、明日の天気予報を確認してみてください。天気予報は予測であり、変更がある場合もあるので、最新の情報を確認することをお勧めします。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 82, "outputTokens": 247, "totalTokens": 329, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T07:54:53.887000+00:00 2026/12/05/[$LATEST]e527c1d3221b49f39660ccc249f40a21 REPORT RequestId: e55e4619-8eb5-41a4-8a68-aa47dab71bb7        Duration: 1579.39 msBilled Duration: 1580 ms        Memory Size: 128 MB     Max Memory Used: 90 MB
vscode ➜ /workspaces/lecture-ai-engineering-2026/simplechat/terraform (lec07) $ 

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

### 実装 の記録

<!-- 実装に取り組んだ場合だけ書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方（実際に戻した場合はその結果）：

### 発展1 の記録

<!-- 発展1 に取り組んだ場合だけ書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：

### 発展2 の記録

<!-- 発展2 に取り組んだ場合だけ書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
