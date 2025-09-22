"""
Zoom Appの権限設定を修正するためのガイドスクリプト
"""

def print_permission_guide():
    """権限設定のガイドを表示"""
    print("🔧 Zoom Appの権限設定を修正してください")
    print("=" * 60)
    print()
    
    print("📋 必要な権限（Scopes）:")
    print("   1. meeting:read:list_meetings")
    print("   2. meeting:read:list_meetings:admin")
    print("   3. meeting:write:create")
    print("   4. meeting:write:update")
    print("   5. meeting:write:delete")
    print("   6. user:read:admin")
    print()
    
    print("🛠️ 権限設定の手順:")
    print("   1. https://marketplace.zoom.us/ にアクセス")
    print("   2. ログインして「Develop」→「Build App」をクリック")
    print("   3. 作成したアプリを選択")
    print("   4. 「Scopes」タブをクリック")
    print("   5. 以下の権限を有効にする:")
    print("      ✅ Meeting:Read")
    print("      ✅ Meeting:Write")
    print("      ✅ User:Read")
    print("   6. 「Save」をクリック")
    print("   7. アプリを「Activate」にする")
    print()
    
    print("⚠️ 重要な注意事項:")
    print("   - 権限を変更した後、アプリを再アクティベートする必要があります")
    print("   - 権限変更後、新しいアクセストークンを取得する必要があります")
    print("   - 一部の権限は管理者の承認が必要な場合があります")
    print()
    
    print("🧪 権限設定後のテスト:")
    print("   1. アプリを再アクティベート")
    print("   2. 以下のコマンドでテスト:")
    print("      python debug_auth.py")
    print("      python main.py")
    print()

def check_current_permissions():
    """現在の権限を確認するテスト"""
    print("🔍 現在の権限を確認中...")
    print("=" * 40)
    
    try:
        from zoom_api import ZoomAPI
        import asyncio
        
        async def test_permissions():
            zoom_api = ZoomAPI()
            
            # 基本的な権限テスト
            print("1. ユーザー情報取得テスト...")
            try:
                user_info = await zoom_api.get_user_info()
                print("   ✅ ユーザー情報取得: 成功")
            except Exception as e:
                print(f"   ❌ ユーザー情報取得: 失敗 - {e}")
            
            print("2. 会議作成テスト...")
            try:
                meeting = await zoom_api.create_meeting({
                    'topic': '権限テスト会議',
                    'duration': 5
                })
                print("   ✅ 会議作成: 成功")
                print(f"   会議ID: {meeting.get('id')}")
            except Exception as e:
                print(f"   ❌ 会議作成: 失敗 - {e}")
            
            print("3. 会議一覧取得テスト...")
            try:
                meetings = await zoom_api.list_meetings({'page_size': 1})
                print("   ✅ 会議一覧取得: 成功")
                print(f"   会議数: {len(meetings.get('meetings', []))}")
            except Exception as e:
                print(f"   ❌ 会議一覧取得: 失敗 - {e}")
                print("   💡 このエラーを修正するには、上記の権限設定を行ってください")
        
        asyncio.run(test_permissions())
        
    except Exception as e:
        print(f"❌ テスト実行エラー: {e}")

def main():
    """メイン実行関数"""
    print("🚀 Zoom App権限設定ガイド")
    print("=" * 60)
    print()
    
    # 権限設定ガイドを表示
    print_permission_guide()
    
    # 現在の権限をテスト
    print("🔍 現在の権限状況を確認します...")
    print()
    check_current_permissions()
    
    print()
    print("🎯 次のステップ:")
    print("   1. 上記の手順で権限を設定")
    print("   2. アプリを再アクティベート")
    print("   3. python main.py でテスト実行")

if __name__ == "__main__":
    main()
