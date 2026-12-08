"""مولّد تلقائياً — مكتبة niflheim_x لـ APL.

مكتبة niflheim_x للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية niflheim_x، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NIFLHEIM_X_FUNCS = {
    "نيفلهيم_كس_كور_أنواع_LLM_إعداد": "niflheim_x.core.types.LLMConfig",
    "نيفلهيم_كس_كور_أنواع_اجينت_إعداد": "niflheim_x.core.types.AgentConfig",
    "نيفلهيم_كس_كور_أنواع_اجينت_ريسبونس": "niflheim_x.core.types.AgentResponse",
    "نيفلهيم_كس_كور_أنواع_تول_استدعاء": "niflheim_x.core.types.ToolCall",
    "نيفلهيم_كس_كور_أنواع_تول_نتيجة": "niflheim_x.core.types.ToolResult",
    "نيفلهيم_كس_كور_أنواع_ستريمينج_توكين": "niflheim_x.core.types.StreamingToken",
    "نيفلهيم_كس_كور_أنواع_ميساج": "niflheim_x.core.types.Message",
    "نيفلهيم_كس_كور_أنواع_ميساج_إلى_قاموس": "niflheim_x.core.types.Message.to_dict",
    "نيفلهيم_كس_كور_أنواع_ميساج_رول": "niflheim_x.core.types.MessageRole",
    "نيفلهيم_كس_كور_أنواع_ميساج_فروم_قاموس": "niflheim_x.core.types.Message.from_dict",
    "نيفلهيم_كس_كور_اجينت_اجينت": "niflheim_x.core.agent.Agent",
    "نيفلهيم_كس_كور_اجينت_اجينت_امسح_ميموري": "niflheim_x.core.agent.Agent.clear_memory",
    "نيفلهيم_كس_كور_اجينت_اجينت_تشات": "niflheim_x.core.agent.Agent.chat",
    "نيفلهيم_كس_كور_اجينت_اجينت_تشات_تدفق": "niflheim_x.core.agent.Agent.chat_stream",
    "نيفلهيم_كس_كور_اجينت_اجينت_تول": "niflheim_x.core.agent.Agent.tool",
    "نيفلهيم_كس_كور_اجينت_اجينت_جلب_افيلابل_تولس": "niflheim_x.core.agent.Agent.get_available_tools",
    "نيفلهيم_كس_كور_اجينت_اجينت_جلب_كونفيرساتيون_هيستوري": "niflheim_x.core.agent.Agent.get_conversation_history",
    "نيفلهيم_كس_كور_اجينت_اجينت_ريجيستير_تول": "niflheim_x.core.agent.Agent.register_tool",
    "نيفلهيم_كس_كور_تولس_تول": "niflheim_x.core.tools.Tool",
    "نيفلهيم_كس_كور_تولس_تول_2": "niflheim_x.core.tools.tool",
    "نيفلهيم_كس_كور_تولس_تول_إلى_انثروبيك_فورمات": "niflheim_x.core.tools.Tool.to_anthropic_format",
    "نيفلهيم_كس_كور_تولس_تول_إلى_وبيني_فورمات": "niflheim_x.core.tools.Tool.to_openai_format",
    "نيفلهيم_كس_كور_تولس_تول_ريجيستري": "niflheim_x.core.tools.ToolRegistry",
    "نيفلهيم_كس_كور_تولس_تول_ريجيستري_جلب_انثروبيك_تولس": "niflheim_x.core.tools.ToolRegistry.get_anthropic_tools",
    "نيفلهيم_كس_كور_تولس_تول_ريجيستري_جلب_تول": "niflheim_x.core.tools.ToolRegistry.get_tool",
    "نيفلهيم_كس_كور_تولس_تول_ريجيستري_جلب_وبيني_تولس": "niflheim_x.core.tools.ToolRegistry.get_openai_tools",
    "نيفلهيم_كس_كور_تولس_تول_ريجيستري_ريجيستير_تول": "niflheim_x.core.tools.ToolRegistry.register_tool",
    "نيفلهيم_كس_كور_تولس_تول_ريجيستري_قائمة_تولس": "niflheim_x.core.tools.ToolRegistry.list_tools",
    "نيفلهيم_كس_كور_تولس_تول_ريجيستري_يكسيكوت_تول": "niflheim_x.core.tools.ToolRegistry.execute_tool",
    "نيفلهيم_كس_كور_تولس_جلب_كورينت_وقت": "niflheim_x.core.tools.get_current_time",
    "نيفلهيم_كس_كور_تولس_عشوائي_رقم": "niflheim_x.core.tools.random_number",
    "نيفلهيم_كس_كور_تولس_كالكولاتور": "niflheim_x.core.tools.calculator",
    "نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري": "niflheim_x.core.memory.SQLiteMemory",
    "نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_أضف_ميساج": "niflheim_x.core.memory.SQLiteMemory.add_message",
    "نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_أغلق": "niflheim_x.core.memory.SQLiteMemory.close",
    "نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_امسح_سيسيون": "niflheim_x.core.memory.SQLiteMemory.clear_session",
    "نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_جلب_سيسيون_عدد": "niflheim_x.core.memory.SQLiteMemory.get_session_count",
    "نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_جلب_ميساجيس": "niflheim_x.core.memory.SQLiteMemory.get_messages",
    "نيفلهيم_كس_كور_ميموري_إنشاء_ميموري_باكيند": "niflheim_x.core.memory.create_memory_backend",
    "نيفلهيم_كس_كور_ميموري_فيكتور_ميموري": "niflheim_x.core.memory.VectorMemory",
    "نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_أضف_ميساج": "niflheim_x.core.memory.VectorMemory.add_message",
    "نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_امسح_سيسيون": "niflheim_x.core.memory.VectorMemory.clear_session",
    "نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_جلب_سيسيون_عدد": "niflheim_x.core.memory.VectorMemory.get_session_count",
    "نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_جلب_ميساجيس": "niflheim_x.core.memory.VectorMemory.get_messages",
    "نيفلهيم_كس_كور_ميموري_قاموس_ميموري": "niflheim_x.core.memory.DictMemory",
    "نيفلهيم_كس_كور_ميموري_قاموس_ميموري_أضف_ميساج": "niflheim_x.core.memory.DictMemory.add_message",
    "نيفلهيم_كس_كور_ميموري_قاموس_ميموري_امسح_سيسيون": "niflheim_x.core.memory.DictMemory.clear_session",
    "نيفلهيم_كس_كور_ميموري_قاموس_ميموري_جلب_سيسيون_عدد": "niflheim_x.core.memory.DictMemory.get_session_count",
    "نيفلهيم_كس_كور_ميموري_قاموس_ميموري_جلب_ميساجيس": "niflheim_x.core.memory.DictMemory.get_messages",
    "نيفلهيم_كس_كور_ميموري_ميموري_باكيند": "niflheim_x.core.memory.MemoryBackend",
    "نيفلهيم_كس_كور_ميموري_ميموري_باكيند_أضف_ميساج": "niflheim_x.core.memory.MemoryBackend.add_message",
    "نيفلهيم_كس_كور_ميموري_ميموري_باكيند_امسح_سيسيون": "niflheim_x.core.memory.MemoryBackend.clear_session",
    "نيفلهيم_كس_كور_ميموري_ميموري_باكيند_جلب_سيسيون_عدد": "niflheim_x.core.memory.MemoryBackend.get_session_count",
    "نيفلهيم_كس_كور_ميموري_ميموري_باكيند_جلب_ميساجيس": "niflheim_x.core.memory.MemoryBackend.get_messages",
    "نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور": "niflheim_x.core.orchestrator.AgentOrchestrator",
    "نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_جلب_كونفيرساتيون_سوماري": "niflheim_x.core.orchestrator.AgentOrchestrator.get_conversation_summary",
    "نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_ديسكوس": "niflheim_x.core.orchestrator.AgentOrchestrator.discuss",
    "نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_كولابورات": "niflheim_x.core.orchestrator.AgentOrchestrator.collaborate",
    "نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_موديرات_ديسكوسيون": "niflheim_x.core.orchestrator.AgentOrchestrator.moderate_discussion",
    "نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_يكسبورت_كونفيرساتيون": "niflheim_x.core.orchestrator.AgentOrchestrator.export_conversation",
    "نيفلهيم_كس_كور_ورتشيستراتور_ديبات_ورتشيستراتور": "niflheim_x.core.orchestrator.DebateOrchestrator",
    "نيفلهيم_كس_كور_ورتشيستراتور_ديبات_ورتشيستراتور_كوندوكت_ديبات": "niflheim_x.core.orchestrator.DebateOrchestrator.conduct_debate",
    "نيفلهيم_كس_كور_ورتشيستراتور_كونفيرساتيون_تورن": "niflheim_x.core.orchestrator.ConversationTurn",
    "نيفلهيم_كس_لمس_أساس_LLM_ادابتير": "niflheim_x.llms.base.LLMAdapter",
    "نيفلهيم_كس_لمس_أساس_LLM_ادابتير_تدفق_ريسبونس": "niflheim_x.llms.base.LLMAdapter.stream_response",
    "نيفلهيم_كس_لمس_أساس_LLM_ادابتير_جلب_موديل_معلومات": "niflheim_x.llms.base.LLMAdapter.get_model_info",
    "نيفلهيم_كس_لمس_أساس_LLM_ادابتير_جينيرات_ريسبونس": "niflheim_x.llms.base.LLMAdapter.generate_response",
    "نيفلهيم_كس_لمس_أساس_LLM_ادابتير_فاليدات_كونيكتيون": "niflheim_x.llms.base.LLMAdapter.validate_connection",
    "نيفلهيم_كس_لمس_انثروبيك_انثروبيك_ادابتير": "niflheim_x.llms.anthropic.AnthropicAdapter",
    "نيفلهيم_كس_لمس_انثروبيك_انثروبيك_ادابتير_تدفق_ريسبونس": "niflheim_x.llms.anthropic.AnthropicAdapter.stream_response",
    "نيفلهيم_كس_لمس_انثروبيك_انثروبيك_ادابتير_جينيرات_ريسبونس": "niflheim_x.llms.anthropic.AnthropicAdapter.generate_response",
    "نيفلهيم_كس_لمس_وبيني_افتح_AI_ادابتير": "niflheim_x.llms.openai.OpenAIAdapter",
    "نيفلهيم_كس_لمس_وبيني_افتح_AI_ادابتير_تدفق_ريسبونس": "niflheim_x.llms.openai.OpenAIAdapter.stream_response",
    "نيفلهيم_كس_لمس_وبيني_افتح_AI_ادابتير_جينيرات_ريسبونس": "niflheim_x.llms.openai.OpenAIAdapter.generate_response",
}

NIFLHEIM_X_CONSTS = {
    "نيفلهيم_كس_كور_أنواع_ميساج_رول_TOOL": "niflheim_x.core.types.MessageRole.TOOL",
    "نيفلهيم_كس_كور_أنواع_ميساج_رول_USER": "niflheim_x.core.types.MessageRole.USER",
    "نيفلهيم_كس_كور_أنواع_ميساج_رول_اسيستانت": "niflheim_x.core.types.MessageRole.ASSISTANT",
    "نيفلهيم_كس_كور_أنواع_ميساج_رول_سيستيم": "niflheim_x.core.types.MessageRole.SYSTEM",
}

IMPORT_MODULES = ['niflheim_x', 'niflheim_x.core.agent', 'niflheim_x.core.memory', 'niflheim_x.core.orchestrator', 'niflheim_x.core.tools', 'niflheim_x.core.types', 'niflheim_x.llms.anthropic', 'niflheim_x.llms.base', 'niflheim_x.llms.openai']
IMPORT_CHECK = r"(?<![\w.])(?:niflheim_x)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NIFLHEIM_X_HELP = [
    "# niflheim_x - مكتبة niflheim_x للغة APL",
]

_NIFLHEIM_X_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _niflheim_x_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NIFLHEIM_X_CONSTS:
        return NIFLHEIM_X_CONSTS[word]
    if word in NIFLHEIM_X_FUNCS:
        return NIFLHEIM_X_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NIFLHEIM_X_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NIFLHEIM_X_TOKEN.sub(_niflheim_x_replace, text)
