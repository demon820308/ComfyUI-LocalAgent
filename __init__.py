"""ComfyUI-LocalAgent: 100% protocol-compatible local backend for Comfy Agent.

Activates ComfyUI's built-in official Agent panel with custom OpenAI-compatible
and Anthropic models, real-time Yjs CRDT canvas editing, and local tool execution.
"""

from __future__ import annotations

import logging

logger = logging.getLogger("ComfyUI-LocalAgent")

NODE_CLASS_MAPPINGS: dict = {}
NODE_DISPLAY_NAME_MAPPINGS: dict = {}
WEB_DIRECTORY = "./web"


def _bootstrap() -> None:
    try:
        from comfy_api import feature_flags
        from server import PromptServer
    except Exception as e:
        logger.warning("[ComfyUI-LocalAgent] Skipping runtime registration outside ComfyUI: %s", e)
        return

    if getattr(PromptServer, "instance", None) is None:
        return

    from .agent_engine import LocalAgentEngine
    from .routes import register_routes

    engine = LocalAgentEngine()
    register_routes(PromptServer.instance.routes, engine)
    feature_flags.set_server_feature("agent", {"state": "ready"})
    logger.info("[ComfyUI-LocalAgent] Activated Comfy Agent panel (state=ready) with OpenAI & Anthropic support.")


_bootstrap()
