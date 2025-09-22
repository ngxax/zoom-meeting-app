"""
認証情報を更新するためのスクリプト
"""

import os
from dotenv import load_dotenv, set_key

def update_credentials():
    """認証情報を更新する"""
    print("🔧 認証情報の更新")
    print("現在の設定:")
    
    # 現在の設定を表示
    load_dotenv()
    print(f"Account ID: {os.getenv('ZOOM_ACCOUNT_ID')}")
    print(f"Client ID: {os.getenv('ZOOM_CLIENT_ID')}")
    print(f"Client Secret: {os.getenv('ZOOM_CLIENT_SECRET')}")
    
    print("\n新しい認証情報を入力してください（空白の場合は現在の値を保持）:")
    
    # 新しい値を入力
    new_account_id = input("Account ID: ").strip()
    new_client_id = input("Client ID: ").strip()
    new_client_secret = input("Client Secret: ").strip()
    
    # .envファイルを更新
    env_file = '.env'
    
    if new_account_id:
        set_key(env_file, 'ZOOM_ACCOUNT_ID', new_account_id)
        print("✅ Account IDを更新しました")
    
    if new_client_id:
        set_key(env_file, 'ZOOM_CLIENT_ID', new_client_id)
        print("✅ Client IDを更新しました")
    
    if new_client_secret:
        set_key(env_file, 'ZOOM_CLIENT_SECRET', new_client_secret)
        print("✅ Client Secretを更新しました")
    
    print("\n🎉 認証情報の更新が完了しました")
    print("再度テストを実行してください: python debug_auth.py")

if __name__ == "__main__":
    update_credentials()
