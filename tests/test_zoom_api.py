"""
Zoom API のテストファイル
"""

import pytest
import asyncio
from unittest.mock import Mock, patch, AsyncMock
from zoom_api import ZoomAPI, ZoomAPIError


class TestZoomAPI:
    """ZoomAPIクラスのテスト"""

    @pytest.fixture
    def zoom_api(self):
        """テスト用のZoomAPIインスタンスを作成"""
        with patch.dict('os.environ', {
            'ZOOM_ACCOUNT_ID': 'test_account_id',
            'ZOOM_CLIENT_ID': 'test_client_id',
            'ZOOM_CLIENT_SECRET': 'test_client_secret'
        }):
            return ZoomAPI()

    @pytest.mark.asyncio
    async def test_get_access_token_success(self, zoom_api):
        """アクセストークン取得の成功テスト"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'access_token': 'test_token',
            'expires_in': 3600
        }
        mock_response.status_code = 200

        with patch('requests.post', return_value=mock_response):
            token = await zoom_api.get_access_token()
            assert token == 'test_token'

    @pytest.mark.asyncio
    async def test_get_access_token_failure(self, zoom_api):
        """アクセストークン取得の失敗テスト"""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.text = '{"error": "invalid_client"}'

        with patch('requests.post', return_value=mock_response):
            with pytest.raises(ZoomAPIError):
                await zoom_api.get_access_token()

    @pytest.mark.asyncio
    async def test_get_user_info_success(self, zoom_api):
        """ユーザー情報取得の成功テスト"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com'
        }
        mock_response.status_code = 200

        with patch('requests.get', return_value=mock_response), \
             patch.object(zoom_api, 'get_access_token', return_value='test_token'):
            user_info = await zoom_api.get_user_info()
            assert user_info['first_name'] == 'Test'
            assert user_info['last_name'] == 'User'
            assert user_info['email'] == 'test@example.com'

    @pytest.mark.asyncio
    async def test_create_meeting_success(self, zoom_api):
        """会議作成の成功テスト"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': '123456789',
            'topic': 'Test Meeting',
            'join_url': 'https://zoom.us/j/123456789',
            'password': 'test123',
            'start_time': '2025-01-01T10:00:00Z',
            'duration': 60
        }
        mock_response.status_code = 200

        with patch('requests.post', return_value=mock_response), \
             patch.object(zoom_api, 'get_access_token', return_value='test_token'):
            meeting = await zoom_api.create_meeting()
            assert meeting['id'] == '123456789'
            assert meeting['topic'] == 'Test Meeting'

    @pytest.mark.asyncio
    async def test_create_meeting_with_config(self, zoom_api):
        """カスタム設定での会議作成テスト"""
        config = {
            'topic': 'Custom Meeting',
            'duration': 120
        }
        
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': '987654321',
            'topic': 'Custom Meeting',
            'duration': 120
        }
        mock_response.status_code = 200

        with patch('requests.post', return_value=mock_response), \
             patch.object(zoom_api, 'get_access_token', return_value='test_token'):
            meeting = await zoom_api.create_meeting(config)
            assert meeting['topic'] == 'Custom Meeting'
            assert meeting['duration'] == 120

    def test_generate_password(self, zoom_api):
        """パスワード生成のテスト"""
        password = zoom_api.generate_password(8)
        assert len(password) == 8
        assert password.isalnum()

    def test_generate_password_different_lengths(self, zoom_api):
        """異なる長さのパスワード生成テスト"""
        for length in [4, 8, 12, 16]:
            password = zoom_api.generate_password(length)
            assert len(password) == length

    @pytest.mark.asyncio
    async def test_list_meetings_success(self, zoom_api):
        """会議一覧取得の成功テスト"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'meetings': [
                {
                    'id': '111111111',
                    'topic': 'Meeting 1',
                    'start_time': '2025-01-01T10:00:00Z'
                },
                {
                    'id': '222222222',
                    'topic': 'Meeting 2',
                    'start_time': '2025-01-02T11:00:00Z'
                }
            ]
        }
        mock_response.status_code = 200

        with patch('requests.get', return_value=mock_response), \
             patch.object(zoom_api, 'get_access_token', return_value='test_token'):
            meetings = await zoom_api.list_meetings()
            assert len(meetings['meetings']) == 2
            assert meetings['meetings'][0]['topic'] == 'Meeting 1'

    @pytest.mark.asyncio
    async def test_delete_meeting_success(self, zoom_api):
        """会議削除の成功テスト"""
        mock_response = Mock()
        mock_response.status_code = 204

        with patch('requests.delete', return_value=mock_response), \
             patch.object(zoom_api, 'get_access_token', return_value='test_token'):
            result = await zoom_api.delete_meeting('123456789')
            assert result is True

    @pytest.mark.asyncio
    async def test_get_meeting_details_success(self, zoom_api):
        """会議詳細取得の成功テスト"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': '123456789',
            'topic': 'Test Meeting',
            'start_time': '2025-01-01T10:00:00Z',
            'duration': 60,
            'settings': {
                'host_video': True,
                'participant_video': True
            }
        }
        mock_response.status_code = 200

        with patch('requests.get', return_value=mock_response), \
             patch.object(zoom_api, 'get_access_token', return_value='test_token'):
            details = await zoom_api.get_meeting_details('123456789')
            assert details['id'] == '123456789'
            assert details['topic'] == 'Test Meeting'

    def test_zoom_api_initialization_missing_env_vars(self):
        """環境変数が不足している場合のテスト"""
        with patch.dict('os.environ', {}, clear=True):
            with pytest.raises(ZoomAPIError):
                ZoomAPI()

    def test_zoom_api_initialization_partial_env_vars(self):
        """環境変数が部分的に不足している場合のテスト"""
        with patch.dict('os.environ', {
            'ZOOM_ACCOUNT_ID': 'test_account_id',
            'ZOOM_CLIENT_ID': 'test_client_id'
            # ZOOM_CLIENT_SECRET が不足
        }):
            with pytest.raises(ZoomAPIError):
                ZoomAPI()


if __name__ == '__main__':
    pytest.main([__file__])
