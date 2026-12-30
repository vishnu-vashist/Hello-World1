import logging
import os
from typing import Optional
from bedrock_agentcore.memory.integrations.strands.config import AgentCoreMemoryConfig, RetrievalConfig
from bedrock_agentcore.memory.integrations.strands.session_manager import AgentCoreMemorySessionManager

MEMORY_ID = os.getenv("MEMORY_SHAREDMEMORY_ID")
REGION = os.getenv("AWS_REGION")
# The SDK app's logger prints in the agentcore dev pane; a module logger's warning does not (CLI 1.0.2)
logger = logging.getLogger("bedrock_agentcore.app")

def get_memory_session_manager(session_id: str, actor_id: str) -> Optional[AgentCoreMemorySessionManager]:
    if not MEMORY_ID:
        logger.warning("MEMORY_SHAREDMEMORY_ID is not set, so this agent runs WITHOUT memory. Run agentcore deploy first.")
        return None

    retrieval_config = {
        f"/users/{actor_id}/facts": RetrievalConfig(top_k=3, relevance_score=0.3),
        # The SUMMARIZATION strategy stores each session's summary under /summaries/<actor_id>/<session_id>
        f"/summaries/{actor_id}/": RetrievalConfig(top_k=3, relevance_score=0.3)
    }

    return AgentCoreMemorySessionManager(
        AgentCoreMemoryConfig(
            memory_id=MEMORY_ID,
            session_id=session_id,
            actor_id=actor_id,
            retrieval_config=retrieval_config,
        ),
        REGION
    )