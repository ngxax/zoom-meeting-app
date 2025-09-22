# Zoom会議自動作成システム

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Security](https://img.shields.io/badge/Security-Hardened-red.svg)](SECURITY.md)

Zoom APIを使用してZoom会議を自動作成するPythonアプリケーションです。Server-to-Server OAuth認証を使用して、プログラムからZoom会議を作成・管理できます。

## 🔒 セキュリティ

このプロジェクトは以下のセキュリティ対策を実装しています：

- ✅ 環境変数による機密情報管理
- ✅ .gitignoreによる機密ファイルの除外
- ✅ アクセストークンの適切な管理
- ✅ エラーハンドリングとログ管理
- ✅ 型ヒントによるコード安全性の向上

## 🚀 機能

- **会議の自動作成**: プログラムからZoom会議を自動生成
- **Server-to-Server OAuth認証**: 安全な認証方式
- **会議管理**: 会議の作成、一覧表示、削除
- **カスタマイズ可能**: 会議設定の柔軟なカスタマイズ
- **エラーハンドリング**: 包括的なエラー処理とログ出力
- **環境変数管理**: 安全な設定管理
- **非同期処理**: asyncioを使用した効率的な非同期処理

## 📋 必要な環境

- Python 3.8以上
- Zoomアカウント（Developerアカウント推奨）
- Zoom App（Server-to-Server OAuth）

## 🛠️ セットアップ

### 1. リポジトリのクローン

```bash
git clone <repository-url>
cd zoom-meeting-app
```

### 2. 仮想環境の作成（推奨）

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 4. Zoom Appの作成

1. [Zoom Marketplace](https://marketplace.zoom.us/)にアクセス
2. 「Develop」→「Build App」をクリック
3. 「Server-to-Server OAuth」を選択
4. アプリ情報を入力して作成
5. 以下の情報を取得：
   - Account ID
   - Client ID
   - Client Secret

### 5. 環境変数の設定

**⚠️ 重要: セキュリティのため、機密情報は環境変数で管理してください**

`env.example`をコピーして`.env`ファイルを作成：

```bash
cp env.example .env
```

`.env`ファイルを編集して、実際の認証情報を設定：

```env
# Zoom API設定（必須）
ZOOM_ACCOUNT_ID=your_actual_account_id
ZOOM_CLIENT_ID=your_actual_client_id
ZOOM_CLIENT_SECRET=your_actual_client_secret

# セキュリティ設定（推奨）
JWT_SECRET=your_32_character_jwt_secret_key
ENCRYPTION_KEY=your_32_character_encryption_key
```

**🔒 セキュリティ注意事項:**
- `.env`ファイルは絶対にGitにコミットしないでください
- 本番環境では強力なパスワードとキーを使用してください
- 定期的に認証情報を更新してください

## 🎯 使用方法

### 基本的な使用方法

```bash
python main.py
```

### カスタム会議作成

```bash
python main.py --custom
```

### 会議管理

```bash
python main.py --manage
```

### ヘルプ表示

```bash
python main.py --help
```

### プログラムでの使用例

```python
import asyncio
from zoom_api import ZoomAPI

async def create_custom_meeting():
    zoom_api = ZoomAPI()
    
    # カスタム設定で会議を作成
    meeting_config = {
        'topic': '重要な会議',
        'duration': 120,  # 2時間
        'start_time': (datetime.now() + timedelta(hours=24)).isoformat(),  # 24時間後
        'settings': {
            'host_video': True,
            'participant_video': True,
            'join_before_host': False,
            'mute_upon_entry': True,
            'waiting_room': True,
            'auto_recording': 'cloud'
        }
    }
    
    try:
        meeting = await zoom_api.create_meeting(meeting_config)
        print('会議が作成されました:', meeting['join_url'])
    except Exception as e:
        print('エラー:', e)

# 実行
asyncio.run(create_custom_meeting())
```

## 📚 API リファレンス

### ZoomAPIクラス

#### `async get_access_token()`
アクセストークンを取得します。

**戻り値**: `str` - アクセストークン

#### `async create_meeting(config=None)`
会議を作成します。

**パラメータ**:
- `config` (Optional[Dict[str, Any]]): 会議設定
  - `topic` (str): 会議名
  - `duration` (int): 会議時間（分）
  - `start_time` (str): 開始時刻（ISO 8601形式）
  - `settings` (Dict): 会議設定
    - `host_video` (bool): ホストのビデオ
    - `participant_video` (bool): 参加者のビデオ
    - `join_before_host` (bool): ホストより先に参加可能
    - `mute_upon_entry` (bool): 参加時のミュート
    - `waiting_room` (bool): 待機室の有効化
    - `auto_recording` (str): 自動録画設定

**戻り値**: `Dict[str, Any]` - 作成された会議情報

#### `async get_user_info()`
ユーザー情報を取得します。

**戻り値**: `Dict[str, Any]` - ユーザー情報

#### `async list_meetings(params=None)`
会議一覧を取得します。

**パラメータ**:
- `params` (Optional[Dict[str, Any]]): 検索パラメータ
  - `type` (str): 会議タイプ
  - `page_size` (int): 1ページあたりの件数

**戻り値**: `Dict[str, Any]` - 会議一覧

#### `async delete_meeting(meeting_id)`
会議を削除します。

**パラメータ**:
- `meeting_id` (str): 会議ID

**戻り値**: `bool` - 削除成功フラグ

#### `async get_meeting_details(meeting_id)`
会議の詳細情報を取得します。

**パラメータ**:
- `meeting_id` (str): 会議ID

**戻り値**: `Dict[str, Any]` - 会議の詳細情報

## 🔧 設定オプション

### デフォルト会議設定

```python
default_config = {
    'topic': '自動生成されたZoom会議',
    'type': 2,  # スケジュールされた会議
    'duration': 60,  # 60分
    'password': '自動生成',  # ランダムパスワード
    'settings': {
        'host_video': True,
        'participant_video': True,
        'join_before_host': False,
        'mute_upon_entry': True,
        'waiting_room': True,
        'auto_recording': 'none'
    },
    'start_time': datetime.now().isoformat(),
    'timezone': 'Asia/Tokyo'
}
```

## 🚨 エラーハンドリング

アプリケーションは以下のエラーを適切に処理します：

- **401 Unauthorized**: 認証エラー
- **400 Bad Request**: リクエストエラー
- **429 Rate Limit**: API制限エラー
- **ネットワークエラー**: 接続エラー

## 🔒 セキュリティ

- 環境変数での秘密情報管理
- アクセストークンの適切な管理
- Base64エンコーディングの正しい実装
- トークンの有効期限管理

## 📝 ログ

アプリケーションは以下の情報をログ出力します：

- 認証プロセス
- 会議作成・削除
- エラー情報
- デバッグ情報

ログファイルは `zoom_app.log` に保存されます。

## 🐍 Python固有の機能

- **型ヒント**: すべての関数に型ヒントを追加
- **非同期処理**: asyncioを使用した効率的な非同期処理
- **カスタム例外**: ZoomAPIErrorクラスによる詳細なエラーハンドリング
- **ログ管理**: Python標準のloggingモジュールを使用
- **環境変数**: python-dotenvによる安全な環境変数管理

## 🔒 セキュリティガイドライン

### 機密情報の管理
- すべてのAPIキー、パスワード、トークンは環境変数で管理
- `.env`ファイルは絶対にGitにコミットしない
- 本番環境では強力な認証情報を使用

### セキュリティチェックリスト
- [ ] 環境変数が正しく設定されている
- [ ] `.env`ファイルが`.gitignore`に含まれている
- [ ] 機密情報がコードに直接書かれていない
- [ ] ログに機密情報が出力されていない

## 🚀 デプロイメント

### 本番環境での設定
1. 強力な認証情報を生成
2. 環境変数を適切に設定
3. ログレベルを適切に設定
4. セキュリティ監査を実施

### Docker対応（将来の拡張）
```dockerfile
# Dockerfile例
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

## 🤝 貢献

1. このリポジトリをフォーク
2. フィーチャーブランチを作成 (`git checkout -b feature/amazing-feature`)
3. セキュリティガイドラインに従って変更をコミット
4. ブランチにプッシュ (`git push origin feature/amazing-feature`)
5. プルリクエストを作成

**貢献時の注意事項:**
- 機密情報を含むコミットは禁止
- セキュリティ関連の変更は事前に議論
- テストを追加してからプルリクエストを作成

## 📄 ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は[LICENSE](LICENSE)ファイルを参照してください。

## 🆘 サポート

### トラブルシューティング
1. 環境変数が正しく設定されているか確認
2. Zoom Appの設定を確認
3. ネットワーク接続を確認
4. ログを確認してエラーメッセージを特定

### セキュリティ問題の報告
セキュリティ関連の問題を発見した場合は、以下の手順で報告してください：
1. 直接メールで報告（公開リポジトリでの報告は避ける）
2. 問題の詳細と再現手順を記載
3. 影響範囲を評価

## 📞 お問い合わせ

- 一般的な質問: GitHubのIssuesページ
- セキュリティ問題: 直接メールで連絡
- 機能要望: GitHubのDiscussionsページ

## 📚 関連ドキュメント

- [Zoom API Documentation](https://marketplace.zoom.us/docs/api-reference)
- [Python Security Best Practices](https://python.org/dev/security/)
- [Environment Variables Security](https://12factor.net/config)
