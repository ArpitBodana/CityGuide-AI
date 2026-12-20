import logging
import time

from langchain.agents.middleware import AgentMiddleware


logger = logging.getLogger("cityguideai.agent")


class AgentLoggingMiddleware(AgentMiddleware):

    def before_agent(self, state, runtime):
        logger.info("========== AGENT STARTED ==========")

        messages = state.get("messages", [])

        if messages:
            logger.info(
                "User input: %s",
                str(messages[-1].content)[:500]
            )

        return None

    def before_model(self, state, runtime):
        logger.info("LLM invocation started")
        return None

    def after_model(self, state, runtime):
        messages = state.get("messages", [])

        if messages:
            message = messages[-1]

            tool_calls = getattr(
                message,
                "tool_calls",
                []
            )

            for tool_call in tool_calls:
                logger.info(
                    "Tool requested: %s | Arguments: %s",
                    tool_call.get("name"),
                    tool_call.get("args")
                )

        logger.info("LLM invocation completed")
        return None

    def after_agent(self, state, runtime):
        logger.info("========== AGENT COMPLETED ==========")
        return None

    def wrap_tool_call(self, request, handler):

        tool_name = request.tool_call.get(
            "name",
            "unknown"
        )

        start_time = time.perf_counter()

        logger.info("Tool execution started: %s", tool_name)

        try:
            result = handler(request)

            elapsed = time.perf_counter() - start_time

            logger.info(
                "Tool execution successful: %s | Duration: %.2fs",
                tool_name,
                elapsed
            )

            return result

        except Exception:
            logger.exception(
                "Tool execution failed: %s",
                tool_name
            )
            raise