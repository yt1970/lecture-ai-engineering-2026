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

- 気づき・疑問：3にチャットボットに必要なリソースが格納されていると思うが、どこに格納されているのかどうやって確認すればいいのかわからなかった。

調査の結果、terraform state list を実行することで、現在管理されているリソースの全体像を確認できることがわかった。そこから aws_s3_object というリソースを見つけ出し、それらが aws_s3_bucket.website というバケット内に配置されていることを特定することができた。また、AWSマネジメントコンソールのS3サービスを開くことで、実際にバケット内に index.html などのファイルが正しく配置されているかを目で確認できることも確認しました。Terraformの操作と実際のAWSリソースの状態を紐付けるために、コンソールでの確認も非常に有効な手段だと気づきました。

## 宿題

<!-- 基礎・実装・発展1・発展2のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 および 発展1
- やったこと：演習の STEP 1〜5 で AWS へのデプロイ、ログイン、チャット、認証、Lambdaログの確認を完了した。続けて、公開範囲、構成、月額推論料金を整理した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
     - 動作：チャット画面から質問を送信し、Nova Liteが回答を返した。2026-12-05 07:54頃に確認した2回では、1回目は入力3トークン、出力66トークン、実行時間2650.80 ms、2回目は入力82トークン、出力247トークン、実行時間1579.39 msだった（時刻はUTC、トークン数はLambdaログのBedrock responseのusageの値、実行時間はLambdaログのREPORTのDurationの値）。使用モデルは us.amazon.nova-lite-v1:0。
     - 公開範囲：Chat画面とAPIの入口はインターネットから到達できたが、APIへ認証なしで呼ぶと HTTP 401 が返ってきた。ログイン可能なのはterraform.tfvarsファイルでallowed_emails に登録した自分のメールアドレスだけで、サインアップ画面がないため、ほかの利用者は追加登録できない。
     - 構成：表の役割のリソースは次の通り。
          - 画面ファイルは aws_s3_bucket.website と aws_s3_object.index_html、aws_s3_object.config_js、aws_s3_object.frontend[...] に保存されている。 
          - 配信は、aws_cloudfront_distribution.website が行なっている。
     - 月額試算：
          - Amazon Bedrock の料金ページ でus.amazon.nova-lite-v1:0の料金を調べ、入力単価を1トークンあたり$0.00000006、出力単価を1トークンあたり$0.00000024として確認した。Lambdaログの使用量を確認した2回目の82入力トークン、247出力トークンを1回あたりの基準とした。
          - 利用者 100 人 × 1 日 10 回 × 20 日 = 月 20,000 回で試算した。
          - 月額推論料金 =20,000 × (82 × $0.00000006 + 247 × $0.00000024)= $1.284（約1.28ドル/月）
          - Lambdaの料金
               - Lambdaの料金は、リクエスト数と実行時間に応じて課金される。料金ページで確認したところ、リクエスト分の料金は100万リクエストあたり$0.2であり、無料枠は毎月100万リクエスト。コンピューティングはGB-秒単位で課金され、毎月400,000GB-秒の無料枠がある。
               - ログから、Lambdaは128MBで実行している。
               - 前項のとおり、試算値は月20,000リクエスト。平均実行時間を2秒と仮定すると、
                    20,000 × 0.125GB × 2秒 = 5,000GB-秒
               - リクエスト分の料金は月20,000回であり、無料枠内
               - コンピューティングも5,000GB-秒で無料枠内
          - API Gatewayの料金
               - API Gatewayの料金は、リクエスト数に応じて課金される。料金ページで確認したところ、REST APIの場合、リクエスト分の料金は100万リクエストあたり$3.50であり、無料枠は毎月100万リクエストである。
               - 前述の通り、試算値は月20,000リクエストであり、無料枠内
          - CloudFrontの料金
               - CloudFrontの料金は、データ転送量とリクエスト数に応じて課金される。
               - その料金は利用者がコンテンツを受け取る地域によって定まっている。
               - 利用者は主に日本と想定したため、日本向けのデータ転送料金約$0.114/GB、HTTPSリクエスト料金約$0.0120/10,000リクエストを基準にした。
               - 画面読み込み回数とチャット応答回数は別に仮定した。
                    - 利用者100人が1日10回質問し、月20営業日利用するので、チャット応答は20,000回とした。
                    - 画面は利用者100人が1日1回開くと仮定し、画面読み込みは100人 × 20日 = 2,000回とした。
                    - また、画面ファイルを500KB、チャット応答を1KBと仮定した。
                    - その結果、データ転送量は次の通り。
                         - 画面読み込み：2,000回 × 0.5MB = 1,000MB
                         - チャット応答：20,000回 × 0.001MB = 20MB
                         - 合計：1,020MB ≒ 1.02GB
                    - 無料枠はデータ転送量1TB、HTTPSリクエスト1,000万回であり、この範囲内。
          - S3の料金
               - S3はリージョンus-east-1で作成した。AWS料金ページで確認したところ、S3 Standardの場合、ストレージは最初の50TBまで1GBあたり月$0.023、PUTリクエストは1,000回あたり$0.005、GETリクエストは1,000回あたり$0.0004である。
               - フロントエンドのビルド成果物は、手元で確認したところ、index.html、CSS、JavaScriptを合わせて約1.1MBであった。config.jsを含めても、保存容量は無料枠の5GBを大きく下回る。
               - PUTリクエストは、配布した画面ファイルのアップロード回数を数えると数回であり、2,000回の無料枠内である。
               - GETリクエストは、画面を2,000回開き、HTML・設定・CSS・JavaScriptの取得を各回に仮定すると8,000回程度となり、20,000回の無料枠内である。実際にはブラウザキャッシュやCloudFrontキャッシュによりオリジンのGETは減る可能性がある。
               - 本アプリはブラウザからCloudFront経由で画面を取得し、S3からCloudFrontへの転送料金は発生しない。インターネットへの直接転送も想定していないため、データ転送アウトは無料枠内である。
               - 無料枠なしの場合、ストレージ約1.1MB、PUT数回、GET約8,000回、直接転送0GBを仮定すると、月額は概ね0ドルである。無料枠適用後では無料枠の範囲内なので、S3料金は0ドルと試算した。
               - S3の無料枠は新規アカウントから最初の12か月間で、ストレージ5GB、GETリクエスト20,000回、PUTリクエスト2,000回、データ転送アウト100GB/月である。
          - CloudWatch Logsの料金
               - CloudWatch Logsはリージョンus-east-1で作成した。Lambdaのロググループは、デフォルト設定の保持期間7日である。料金ページで確認したところ、ログの取り込みは1GBあたり$0.50、保存は1GB-monthあたり$0.03である。
               - 毎月20,000回のLambda呼び出しについて、1回あたりのログ量を1KBと保守的に仮定すると、月の取り込み量は約20MB＝0.02GBとなる。実際のログ量に差はあるが、この利用量では無料枠の取り込み5GBを下回る。
               - 7日間保持する場合、保存量も無料枠の5GBを下回ると想定する。
               - 無料枠なしの場合の概算式は、取り込み0.02GB × $0.50 + 保存料である。ただし、取り込み料は約$0.01、保存は無料枠内の想定なら0ドルとなる。
               - CloudWatch Logsの無料枠は、通常1か月あたり取り込み5GB、アーカイブストレージ5GB、Logs Insightsでのスキャン5GBである。今回の利用量は取り込みと保存の無料枠内なので、CloudWatch Logs料金は0ドルと試算した。
- AI ツールを使った箇所と、自分で確かめた範囲： 
　Terraform state の確認方法や記述を整理するためにAIを参考にした。実際のplan、apply、curl、Lambdaログ、公開範囲は自分のターミナルとAWSコンソールで確認した。
　料金の調査とまとめについても、根拠のURLを確認しながら、AIの整理を参考にした。実際の料金はAWS料金ページで確認した。
- 気づき・疑問：AWS料金体系は複雑で、無料枠があるものの、利用量が増えると料金が発生する。今回の試算では、Lambda、API Gateway、CloudFront、S3、CloudWatch Logsの各サービスで無料枠内に収まる想定で計算したが、実際の利用状況によっては料金が変動する可能性がある。特に、トークン数やリクエスト数が増えると、Amazon Bedrockの推論料金が大きくなることに注意が必要であると感じた。

### 実装 の記録

<!-- 実装に取り組んだ場合だけ書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方（実際に戻した場合はその結果）：

### 発展1 の記録

<!-- 発展1 に取り組んだ場合だけ書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：LambdaからGemini APIの`generateContent`へHTTP POSTで接続した。モデルは`gemini-3.5-flash-lite`。
- APIの仕様（認証・リクエストとレスポンスの形）：リクエストは`contents`に会話を入れ、各発言を`parts`の`text`で表す。画面との履歴では`assistant`を使い、Geminiへ送るときだけ`model`に変換した。生成設定は`generationConfig`の`maxOutputTokens: 512`、`temperature: 0.7`、`topP: 0.9`。回答は`candidates[0].content.parts`内のテキストを連結して取得する。トークン数は`usageMetadata`の`promptTokenCount`、`candidatesTokenCount`、`totalTokenCount`で確認した。Bedrockでは`messages`・`content`・`assistant`と`usage`を使い、GeminiとはJSONの構造・項目名が異なる。
- APIキーの渡し方：APIキーはAWS Secrets Managerの`simplechat/gemini-api-key`に保存した。Terraformではキーの値でなくシークレットARNをLambda環境変数に渡し、Lambda実行ロールには対象のシークレットだけを読む`secretsmanager:GetSecretValue`権限を付けた。Lambdaは`boto3`でキーを取得し、`x-goog-api-key`ヘッダーに設定する。キーの値はコードやTerraform変数に書いていない。
- 観測した失敗と、その原因・修正の根拠：最初の`curl`はコンテナで`GEMINI_API_KEY`が未設定だったためHTTP 403（`Permission denied on the service`）になった。未設定を確認してキーを設定すると、同じリクエストで回答が返った。Lambdaでは出力上限512トークンのとき、出力508トークンで`finishReason: MAX_TOKENS`となった。上限到達による回答途中終了と判断した。上限到達に至った質問は「ReactとViteについて初心者にもわかるように教えて 。」であった。出力上限の引き上げは発展２で実施。
- 動作の結果（Lambdaのログなど）：Geminiへの切り替え時のTerraform planは1件追加・1件変更・削除なし。画面表記とLambdaログの更新時は、ハッシュ付きJavaScriptファイルの入れ替えを含め1件追加・2件変更・1件削除となり、Lambdaと`index.html`を更新した。画面からの質問に回答が返ることを確認した。ログの時刻はUTC。
     - 2026-12-06 10:05:44：入力2、出力11、合計13トークン。`STOP`、Lambda実行時間3235.48 ms。
     - 2026-12-06 10:06:18：入力34、出力69、合計103トークン。`STOP`、Lambda実行時間5943.61 ms。
     - 2026-12-06 10:06:30：入力108、出力59、合計167トークン。`STOP`、Lambda実行時間860.01 ms。
     - 2026-12-06 10:06:40：入力172、出力36、合計208トークン。`STOP`、Lambda実行時間879.47 ms。
     - 2026-12-06 10:07:13：入力225、出力508、合計733トークン。`MAX_TOKENS`、Lambda実行時間2632.66 ms。
- 作業中に理解のため確認したこと：
     - Terraformの`resource`は管理対象を作成・変更し、`data`は情報を読み取り、`locals`は再利用する値を定義する。`depends_on`はTerraformがリソースを処理する順序を指定する。ARNは`:`で項目を区切り、Terraformの属性参照は`.`でたどる。
     - Lambda実行ロールのIAM権限でAWS Secrets Managerを読み、取得したAPIキーでGoogle Gemini APIを認証する。AWSへの権限とGemini APIへの認証は別の仕組み。
     - Python標準ライブラリの`urllib.request`でHTTPリクエストを組み立て、`urlopen`で送信する。`POST`は処理を依頼し、`PUT`・`PATCH`は既存データの置換・一部更新に使う。Bedrockの`invoke_model`はAWSのモデルAPIを呼び出す操作。
     - Reactは画面を部品として作るライブラリ、JSXはJavaScript内に画面構造を書く構文（この画面では`.jsx`ファイルを使用）、Viteはソースをブラウザー用ファイルへビルドするツール。画面変更後は再ビルドし、Terraformで成果物を配信先へ反映する。


### 発展2 の記録

<!-- 発展2 に取り組んだ場合だけ書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
     - Blue（live v1）の長い質問「ReactとViteについて初心者にもわかるように教えて 。」では、2026-12-07 20:42 UTCに入力235・出力508・合計743トークン、`MAX_TOKENS`、実行時間3643.53 msで回答が途中終了した。「続きを」の応答では、会話履歴を含むため入力747・出力321・合計1068トークン、`STOP`、実行時間2848.99 msだった。
     - Green は同じ長い質問に1回で最後まで回答し、`STOP`で終了することを合格条件とする。実際の入力・出力トークン数とGeminiの公式単価から料金を計算し、Greenの1回分がBlueの2回分以下か比較する。
- 2-1 Green の変更：`simplechat/lambda/index.py`のGemini生成設定で、`maxOutputTokens`を512から1024へ変更した。モデル名、temperature、topPは変更しない。Blueで途中終了した長い回答を、Greenでは1回で最後まで返せるかを確認するための変更である。
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：エイリアス化は`Plan: 3 to add, 3 to change, 2 to destroy.`、カナリアは`Plan: 0 to add, 2 to change, 0 to destroy.`であった。切り替え・切り戻しは未実施。
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：`live`エイリアスを30回呼び、バージョン1が26回、バージョン2が4回実行された。設定した10%とおおむね一致した。短い`Hello`では両バージョンとも入力2・出力9トークン、`STOP`で、通常の回答は返った。一方、連続呼び出しによりGemini APIのHTTP 429が複数回発生した。
     - 同じ長い質問（「React/Vite」の質問）をバージョン1とバージョン2へ直接呼び、両バージョンの差を確認した。バージョン1は入力12・出力508・合計520トークン、`MAX_TOKENS`、実行時間4797.90 msで回答が「しかし、現在は」のところで途中終了した。
     - バージョン2は入力12・出力703・合計715トークン、`STOP`、実行時間5126.23 msで、本文は最後まで完結した。別のスペースを含む同じ質問でも入力12・出力588・合計600トークン、`STOP`、実行時間2527.32 msだった。これらは会話履歴を空にして1回だけ呼び出した結果である。
- 2-1 料金の比較：Gemini 3.5 Flash-Liteの公式単価は、入力が100万トークンあたり$0.30、出力が100万トークンあたり$2.50である。
     - Blueの記録済み2回分は、入力235・出力508と、会話履歴を含む2回目の入力747・出力321を合計し、入力982・出力829トークンである。料金は$982×$0.00000030＋$829×$0.00000250＝約$0.0023671である。
     - Greenの同じReact/Viteの直接1回は入力12・出力703トークンで、料金は約$0.0017611である。Greenの1回分はBlueの記録済み2回分の約74.4%で、約25.6%安い計算である。差額は約$0.000606である。
     - 「続きを」の2回目では、元の質問と途中までの回答を会話履歴として再入力するため、単なる短い質問より入力トークンが多くなる。今回の比較では、この会話履歴を含む分がBlueの料金を押し上げる要因となった。
- 2-1 切り替えたか、切り戻したか、その理由：現時点では切り替えも切り戻しも行っていない。Greenは同じReact/Viteの長い質問で回答が完結し、実測料金も記録済みのBlueの2回分より安かったが、切り替え判断を宿題へ記録する段階である。利用者に影響を与える切り替え操作は実施していない。
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：時間の都合で、発展２−２の作業は実施していない。
- 2-2 ① デプロイの報告と、自分の判断：同上。
- 2-2 ② カナリアの状況の報告と、自分の判断：同上。
- 2-2 ③ 切り替えの報告と、自分の判断：同上。
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：同上。

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：実施した。
- `terraform destroy` の最後の行：Apply complete! Resources: 0 added, 0 changed, 38 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：Versions: 28 件を削除しました。DeleteMarkers: 17 件を削除しました。state 用バケットを削除しました。
