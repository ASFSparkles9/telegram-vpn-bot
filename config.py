from typing import List

from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    bot_token: str = Field(..., env="BOT_TOKEN")
    xui_url: str = Field(..., env="XUI_URL")  # Default/Netherlands x-ui URL
    netherlands_xui_url: str = Field("", env="NETHERLANDS_XUI_URL")  # Netherlands x-ui URL (optional, falls back to xui_url)
    finland_xui_url: str = Field("https://asfsparkles.ru:64444/finland/panel", env="FINLAND_XUI_URL")
    xui_username: str = Field(..., env="XUI_USERNAME")
    xui_password: str = Field(..., env="XUI_PASSWORD")
    database_url: str = Field("sqlite+aiosqlite:///./vpn_bot.db", env="DATABASE_URL")
    admin_ids: str = Field(default="", env="ADMIN_IDS")
    referral_bonus_days: int = Field(7, env="REFERRAL_BONUS_DAYS")
    referral_bonus_balance: int = Field(100, env="REFERRAL_BONUS_BALANCE")
    default_inbound_id: int = Field(1, env="DEFAULT_INBOUND_ID")
    netherlands_inbound_id: int = Field(1, env="NETHERLANDS_INBOUND_ID")
    finland_inbound_id: int = Field(2, env="FINLAND_INBOUND_ID")
    vpn_server_address: str = Field(..., env="VPN_SERVER_ADDRESS")  # Netherlands server address
    finland_server_address: str = Field("", env="FINLAND_SERVER_ADDRESS")  # Finland server address (optional, falls back to vpn_server_address)
    vpn_server_port: int = Field(443, env="VPN_SERVER_PORT")
    vpn_server_name: str = Field("", env="VPN_SERVER_NAME")  # Format: "🇳🇱 Нидерланды" or "Netherlands"
    
    def get_server_address(self, server: str = "netherlands") -> str:
        """Get server address for specific server"""
        if server == "finland" and self.finland_server_address:
            return self.finland_server_address
        return self.vpn_server_address
    
    def get_xui_url(self, server: str = "netherlands") -> str:
        """Get x-ui URL for specific server"""
        import logging
        logger = logging.getLogger(__name__)
        
        if server == "finland":
            url = self.finland_xui_url or self.xui_url
        elif server == "netherlands":
            url = self.netherlands_xui_url or self.xui_url
        else:
            url = self.xui_url
        
        logger.debug("get_xui_url(%s) = %s", server, url)
        return url

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @property
    def admin_ids_list(self) -> List[int]:
        if isinstance(self.admin_ids, str):
            # Handle comma-separated values
            return [int(x.strip()) for x in self.admin_ids.split(",") if x.strip().isdigit()]
        elif isinstance(self.admin_ids, int):
            # Handle single integer
            return [self.admin_ids]
        return self.admin_ids


settings = Settings()
