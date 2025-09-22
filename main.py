"""
Zoom APIを使用してZoom会議を自動作成するPythonアプリケーション
メイン実行ファイル
"""

import asyncio
import logging
from datetime import datetime, timedelta
from zoom_api import ZoomAPI, ZoomAPIError

# ログ設定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('zoom_app.log')
    ]
)
logger = logging.getLogger(__name__)


async def main():
    """メイン実行関数"""
    try:
        print("🚀 Zoom会議自動作成アプリケーションを開始します...\n")
        
        # ZoomAPIインスタンスを作成
        zoom_api = ZoomAPI()
        
        # ユーザー情報を取得
        print("👤 ユーザー情報を取得中...")
        user_info = await zoom_api.get_user_info()
        print(f"ユーザー名: {user_info.get('first_name', '')} {user_info.get('last_name', '')}")
        print(f"メールアドレス: {user_info.get('email', '')}\n")
        
        # 会議を作成
        meeting_config = {
            'topic': 'テスト会議 - 自動生成',
            'duration': 30,  # 30分
            'start_time': (datetime.now() + timedelta(minutes=5)).isoformat(),  # 5分後開始
            'settings': {
                'host_video': True,
                'participant_video': True,
                'join_before_host': False,
                'mute_upon_entry': False,
                'waiting_room': True,
                'auto_recording': 'none'
            }
        }
        
        meeting = await zoom_api.create_meeting(meeting_config)
        
        # 会議情報を表示
        print("🎉 会議が正常に作成されました！\n")
        print("📋 会議情報:")
        print(f"   会議ID: {meeting.get('id', 'N/A')}")
        print(f"   パスワード: {meeting.get('password', 'N/A')}")
        print(f"   参加URL: {meeting.get('join_url', 'N/A')}")
        print(f"   開始時刻: {datetime.fromisoformat(meeting.get('start_time', '').replace('Z', '+00:00')).strftime('%Y年%m月%d日 %H:%M:%S')}")
        print(f"   会議名: {meeting.get('topic', 'N/A')}")
        print(f"   主催者: {user_info.get('first_name', '')} {user_info.get('last_name', '')}")
        print(f"   時間: {meeting.get('duration', 'N/A')}分\n")
        
        # 会議一覧を表示（オプション）
        print("📅 最近の会議一覧:")
        try:
            meetings = await zoom_api.list_meetings({'page_size': 5})
            for i, meeting_item in enumerate(meetings.get('meetings', []), 1):
                start_time_str = meeting_item.get('start_time', '')
                if start_time_str:
                    try:
                        start_time = datetime.fromisoformat(start_time_str.replace('Z', '+00:00'))
                        time_display = start_time.strftime('%Y年%m月%d日 %H:%M:%S')
                    except ValueError:
                        time_display = start_time_str
                else:
                    time_display = 'N/A'
                print(f"   {i}. {meeting_item.get('topic', 'N/A')} ({meeting_item.get('id', 'N/A')}) - {time_display}")
        except Exception as e:
            print(f"   ⚠️ 会議一覧の取得に失敗しました: {e}")
            print("   💡 Zoom Appの権限設定で 'meeting:read:list_meetings' を有効にしてください")
        
        return meeting
        
    except ZoomAPIError as e:
        logger.error(f"💥 Zoom APIエラーが発生しました: {e}")
        print(f"💥 Zoom APIエラーが発生しました: {e}")
        return None
    except Exception as e:
        logger.error(f"💥 予期しないエラーが発生しました: {e}")
        print(f"💥 予期しないエラーが発生しました: {e}")
        return None


async def create_custom_meeting():
    """カスタム会議作成のサンプル関数"""
    try:
        zoom_api = ZoomAPI()
        
        # カスタム設定で会議を作成
        custom_config = {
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
        
        meeting = await zoom_api.create_meeting(custom_config)
        print(f"カスタム会議が作成されました: {meeting.get('join_url', 'N/A')}")
        return meeting
        
    except ZoomAPIError as e:
        print(f"カスタム会議作成エラー: {e}")
        return None


async def manage_meetings():
    """会議管理のサンプル関数"""
    try:
        zoom_api = ZoomAPI()
        
        # 会議一覧を取得
        meetings = await zoom_api.list_meetings()
        print(f"総会議数: {meetings.get('total_records', 0)}")
        
        # 最初の会議の詳細を取得
        if meetings.get('meetings'):
            first_meeting = meetings['meetings'][0]
            meeting_id = first_meeting.get('id')
            
            if meeting_id:
                details = await zoom_api.get_meeting_details(meeting_id)
                print(f"最初の会議の詳細: {details.get('topic', 'N/A')}")
        
        return meetings
        
    except ZoomAPIError as e:
        print(f"会議管理エラー: {e}")
        return None


def print_usage():
    """使用方法を表示"""
    print("""
使用方法:
    python main.py                    # 基本的な会議作成
    python main.py --custom          # カスタム会議作成
    python main.py --manage          # 会議管理
    python main.py --help            # このヘルプを表示
    """)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--custom":
            asyncio.run(create_custom_meeting())
        elif sys.argv[1] == "--manage":
            asyncio.run(manage_meetings())
        elif sys.argv[1] == "--help":
            print_usage()
        else:
            print("無効な引数です。--helpで使用方法を確認してください。")
    else:
        # デフォルトの実行
        asyncio.run(main())
