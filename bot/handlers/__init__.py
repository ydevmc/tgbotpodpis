from bot.handlers.channel_posts import build_router as build_channel_posts_router
from bot.handlers.common import build_router as build_common_router
from bot.handlers.private import build_router as build_private_router
from bot.handlers.channel_posts import router as channel_posts_router
from bot.handlers.common import router as common_router
from bot.handlers.private import router as private_router

__all__ = [
    "build_common_router",
    "build_private_router",
    "build_channel_posts_router",
    "common_router",
    "private_router",
    "channel_posts_router",
]
