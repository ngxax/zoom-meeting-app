"""
Zoom APIを使用してZoom会議を自動作成するPythonライブラリ
Server-to-Server OAuth認証を使用
"""

import os
import base64
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import requests
from dotenv import load_dotenv

# 環境変数を読み込み
load_dotenv()

# ログ設定
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ZoomAPIError(Exception):
    """Zoom API関連のカスタム例外クラス"""
    pass


class ZoomAPI:
    """Zoom APIとの通信を管理するクラス"""
    
    def __init__(self):
        """ZoomAPIインスタンスを初期化"""
        self.account_id = os.getenv('ZOOM_ACCOUNT_ID')
        self.client_id = os.getenv('ZOOM_CLIENT_ID')
        self.client_secret = os.getenv('ZOOM_CLIENT_SECRET')
        self.base_url = 'https://api.zoom.us/v2'
        self.token_url = 'https://zoom.us/oauth/token'
        self.access_token = None
        self.token_expiry = None
        
        # 必要な環境変数の確認
        required_vars = [self.account_id, self.client_id, self.client_secret]
        if not all(required_vars):
            raise ZoomAPIError("必要な環境変数が設定されていません。.envファイルを確認してください。")
    
    def _get_credentials(self) -> str:
        """
        認証情報をBase64エンコードして返す
        
        Returns:
            str: Base64エンコードされた認証情報
        """
        credentials = f"{self.client_id}:{self.client_secret}"
        return base64.b64encode(credentials.encode()).decode()
    
    async def get_access_token(self) -> str:
        """
        アクセストークンを取得する
        
        Returns:
            str: アクセストークン
            
        Raises:
            ZoomAPIError: トークン取得に失敗した場合
        """
        try:
            # トークンが有効な場合は既存のトークンを返す
            if self.access_token and self.token_expiry and datetime.now() < self.token_expiry:
                return self.access_token
            
            logger.info("🔐 アクセストークンを取得中...")
            
            # 認証情報をBase64エンコード
            credentials = self._get_credentials()
            
            # リクエストデータ
            data = {
                'grant_type': 'account_credentials',
                'account_id': self.account_id
            }
            
            # ヘッダー
            headers = {
                'Authorization': f'Basic {credentials}',
                'Content-Type': 'application/x-www-form-urlencoded'
            }
            
            # トークン取得リクエスト
            response = requests.post(self.token_url, data=data, headers=headers)
            response.raise_for_status()
            
            token_data = response.json()
            self.access_token = token_data['access_token']
            
            # トークンの有効期限を設定（実際の有効期限より少し短く設定）
            expires_in = token_data.get('expires_in', 3600)
            self.token_expiry = datetime.now() + timedelta(seconds=expires_in - 60)
            
            logger.info("✅ アクセストークンの取得に成功しました")
            return self.access_token
            
        except requests.exceptions.RequestException as e:
            error_msg = f"認証エラー: {e.response.text if hasattr(e, 'response') else str(e)}"
            logger.error(f"❌ {error_msg}")
            raise ZoomAPIError(error_msg)
    
    async def get_user_info(self) -> Dict[str, Any]:
        """
        ユーザー情報を取得する
        
        Returns:
            Dict[str, Any]: ユーザー情報
            
        Raises:
            ZoomAPIError: ユーザー情報取得に失敗した場合
        """
        try:
            token = await self.get_access_token()
            
            headers = {
                'Authorization': f'Bearer {token}',
                'Content-Type': 'application/json'
            }
            
            response = requests.get(f"{self.base_url}/users/me", headers=headers)
            response.raise_for_status()
            
            logger.info("✅ ユーザー情報の取得に成功しました")
            return response.json()
            
        except requests.exceptions.RequestException as e:
            error_msg = f"ユーザー情報取得エラー: {e.response.text if hasattr(e, 'response') else str(e)}"
            logger.error(f"❌ {error_msg}")
            raise ZoomAPIError(error_msg)
    
    def generate_password(self, length: int = 8) -> str:
        """
        ランダムなパスワードを生成する
        
        Args:
            length (int): パスワードの長さ
            
        Returns:
            str: 生成されたパスワード
        """
        import string
        import random
        
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))
    
    async def create_meeting(self, config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        会議を作成する
        
        Args:
            config (Optional[Dict[str, Any]]): 会議設定
            
        Returns:
            Dict[str, Any]: 作成された会議情報
            
        Raises:
            ZoomAPIError: 会議作成に失敗した場合
        """
        try:
            token = await self.get_access_token()
            
            # デフォルト設定
            default_config = {
                'topic': '自動生成されたZoom会議',
                'type': 2,  # スケジュールされた会議
                'duration': 60,  # 60分
                'password': self.generate_password(),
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
            
            # デフォルト設定とカスタム設定をマージ
            meeting_config = {**default_config, **(config or {})}
            
            logger.info("📅 会議を作成中...")
            
            headers = {
                'Authorization': f'Bearer {token}',
                'Content-Type': 'application/json'
            }
            
            response = requests.post(
                f"{self.base_url}/users/me/meetings",
                json=meeting_config,
                headers=headers
            )
            response.raise_for_status()
            
            logger.info("✅ 会議の作成に成功しました")
            return response.json()
            
        except requests.exceptions.RequestException as e:
            error_msg = f"会議作成エラー: {e.response.text if hasattr(e, 'response') else str(e)}"
            logger.error(f"❌ {error_msg}")
            raise ZoomAPIError(error_msg)
    
    async def list_meetings(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        会議一覧を取得する
        
        Args:
            params (Optional[Dict[str, Any]]): 検索パラメータ
            
        Returns:
            Dict[str, Any]: 会議一覧
            
        Raises:
            ZoomAPIError: 会議一覧取得に失敗した場合
        """
        try:
            token = await self.get_access_token()
            
            # デフォルトパラメータ
            default_params = {
                'type': 'scheduled',
                'page_size': '30'
            }
            
            # パラメータをマージ
            query_params = {**default_params, **(params or {})}
            
            headers = {
                'Authorization': f'Bearer {token}',
                'Content-Type': 'application/json'
            }
            
            response = requests.get(
                f"{self.base_url}/users/me/meetings",
                params=query_params,
                headers=headers
            )
            response.raise_for_status()
            
            logger.info("✅ 会議一覧の取得に成功しました")
            return response.json()
            
        except requests.exceptions.RequestException as e:
            error_msg = f"会議一覧取得エラー: {e.response.text if hasattr(e, 'response') else str(e)}"
            logger.error(f"❌ {error_msg}")
            raise ZoomAPIError(error_msg)
    
    async def delete_meeting(self, meeting_id: str) -> bool:
        """
        会議を削除する
        
        Args:
            meeting_id (str): 会議ID
            
        Returns:
            bool: 削除成功フラグ
            
        Raises:
            ZoomAPIError: 会議削除に失敗した場合
        """
        try:
            token = await self.get_access_token()
            
            headers = {
                'Authorization': f'Bearer {token}',
                'Content-Type': 'application/json'
            }
            
            response = requests.delete(
                f"{self.base_url}/meetings/{meeting_id}",
                headers=headers
            )
            response.raise_for_status()
            
            logger.info("✅ 会議の削除に成功しました")
            return True
            
        except requests.exceptions.RequestException as e:
            error_msg = f"会議削除エラー: {e.response.text if hasattr(e, 'response') else str(e)}"
            logger.error(f"❌ {error_msg}")
            raise ZoomAPIError(error_msg)
    
    async def get_meeting_details(self, meeting_id: str) -> Dict[str, Any]:
        """
        会議の詳細情報を取得する
        
        Args:
            meeting_id (str): 会議ID
            
        Returns:
            Dict[str, Any]: 会議の詳細情報
            
        Raises:
            ZoomAPIError: 会議詳細取得に失敗した場合
        """
        try:
            token = await self.get_access_token()
            
            headers = {
                'Authorization': f'Bearer {token}',
                'Content-Type': 'application/json'
            }
            
            response = requests.get(
                f"{self.base_url}/meetings/{meeting_id}",
                headers=headers
            )
            response.raise_for_status()
            
            logger.info("✅ 会議詳細の取得に成功しました")
            return response.json()
            
        except requests.exceptions.RequestException as e:
            error_msg = f"会議詳細取得エラー: {e.response.text if hasattr(e, 'response') else str(e)}"
            logger.error(f"❌ {error_msg}")
            raise ZoomAPIError(error_msg)
