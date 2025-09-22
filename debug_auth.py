"""
Zoom API認証のデバッグスクリプト
認証エラーの原因を特定するためのテストスクリプト
"""

import os
import base64
import requests
from dotenv import load_dotenv

# 環境変数を読み込み
load_dotenv()

def test_credentials():
    """認証情報のテスト"""
    print("🔍 認証情報の確認...")
    
    account_id = os.getenv('ZOOM_ACCOUNT_ID')
    client_id = os.getenv('ZOOM_CLIENT_ID')
    client_secret = os.getenv('ZOOM_CLIENT_SECRET')
    
    print(f"Account ID: {account_id}")
    print(f"Client ID: {client_id}")
    print(f"Client Secret: {client_secret[:8]}...{client_secret[-8:] if client_secret else 'None'}")
    
    # 認証情報の存在確認
    if not all([account_id, client_id, client_secret]):
        print("❌ 必要な認証情報が不足しています")
        return False
    
    print("✅ 認証情報は設定されています")
    return True

def test_base64_encoding():
    """Base64エンコーディングのテスト"""
    print("\n🔍 Base64エンコーディングのテスト...")
    
    client_id = os.getenv('ZOOM_CLIENT_ID')
    client_secret = os.getenv('ZOOM_CLIENT_SECRET')
    
    if not client_id or not client_secret:
        print("❌ 認証情報が不足しています")
        return False
    
    credentials = f"{client_id}:{client_secret}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    
    print(f"元の認証情報: {credentials}")
    print(f"Base64エンコード: {encoded_credentials}")
    
    # デコードして確認
    decoded = base64.b64decode(encoded_credentials).decode()
    print(f"デコード確認: {decoded}")
    
    if decoded == credentials:
        print("✅ Base64エンコーディングは正しく動作しています")
        return True
    else:
        print("❌ Base64エンコーディングに問題があります")
        return False

def test_token_request():
    """トークンリクエストのテスト"""
    print("\n🔍 トークンリクエストのテスト...")
    
    account_id = os.getenv('ZOOM_ACCOUNT_ID')
    client_id = os.getenv('ZOOM_CLIENT_ID')
    client_secret = os.getenv('ZOOM_CLIENT_SECRET')
    
    if not all([account_id, client_id, client_secret]):
        print("❌ 認証情報が不足しています")
        return False
    
    # 認証情報をBase64エンコード
    credentials = f"{client_id}:{client_secret}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    
    # リクエストデータ
    data = {
        'grant_type': 'account_credentials',
        'account_id': account_id
    }
    
    # ヘッダー
    headers = {
        'Authorization': f'Basic {encoded_credentials}',
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    
    token_url = 'https://zoom.us/oauth/token'
    
    print(f"リクエストURL: {token_url}")
    print(f"リクエストデータ: {data}")
    print(f"Authorization ヘッダー: Basic {encoded_credentials[:20]}...")
    
    try:
        response = requests.post(token_url, data=data, headers=headers)
        
        print(f"\nレスポンスステータス: {response.status_code}")
        print(f"レスポンスヘッダー: {dict(response.headers)}")
        print(f"レスポンス本文: {response.text}")
        
        if response.status_code == 200:
            print("✅ トークンリクエストが成功しました")
            return True
        else:
            print(f"❌ トークンリクエストが失敗しました (ステータス: {response.status_code})")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ リクエストエラー: {e}")
        return False

def main():
    """メイン実行関数"""
    print("🚀 Zoom API認証デバッグを開始します...\n")
    
    # ステップ1: 認証情報の確認
    if not test_credentials():
        print("\n💥 認証情報の設定を確認してください")
        return
    
    # ステップ2: Base64エンコーディングのテスト
    if not test_base64_encoding():
        print("\n💥 Base64エンコーディングに問題があります")
        return
    
    # ステップ3: トークンリクエストのテスト
    if not test_token_request():
        print("\n💥 トークンリクエストに問題があります")
        print("\n🔧 トラブルシューティング:")
        print("1. Zoom Appが正しく作成されているか確認")
        print("2. Server-to-Server OAuthが有効になっているか確認")
        print("3. 認証情報（Account ID、Client ID、Client Secret）が正しいか確認")
        print("4. Zoom Appの権限設定を確認")
        print("5. Zoom Appがアクティブになっているか確認")
        return
    
    print("\n🎉 すべてのテストが成功しました！")

if __name__ == "__main__":
    main()
