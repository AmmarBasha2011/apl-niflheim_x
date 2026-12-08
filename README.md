# مكتبة niflheim_x للغة APL

مكتبة niflheim_x للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `niflheim_x`.

## التثبيت

```
عمار مكتبة تحميل niflheim_x
```

أو من داخل مشروعك:

```apl
استورد niflheim_x
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `niflheim_x`، فلازم تكون متسطبة:

```
pip install niflheim-x
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 74، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيفلهيم_كس_كور_أنواع_LLM_إعداد` | `niflheim_x.core.types.LLMConfig` | دالة |
| `نيفلهيم_كس_كور_أنواع_اجينت_إعداد` | `niflheim_x.core.types.AgentConfig` | دالة |
| `نيفلهيم_كس_كور_أنواع_اجينت_ريسبونس` | `niflheim_x.core.types.AgentResponse` | دالة |
| `نيفلهيم_كس_كور_أنواع_تول_استدعاء` | `niflheim_x.core.types.ToolCall` | دالة |
| `نيفلهيم_كس_كور_أنواع_تول_نتيجة` | `niflheim_x.core.types.ToolResult` | دالة |
| `نيفلهيم_كس_كور_أنواع_ستريمينج_توكين` | `niflheim_x.core.types.StreamingToken` | دالة |
| `نيفلهيم_كس_كور_أنواع_ميساج` | `niflheim_x.core.types.Message` | دالة |
| `نيفلهيم_كس_كور_أنواع_ميساج_إلى_قاموس` | `niflheim_x.core.types.Message.to_dict` | دالة |
| `نيفلهيم_كس_كور_أنواع_ميساج_رول` | `niflheim_x.core.types.MessageRole` | دالة |
| `نيفلهيم_كس_كور_أنواع_ميساج_فروم_قاموس` | `niflheim_x.core.types.Message.from_dict` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت` | `niflheim_x.core.agent.Agent` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت_امسح_ميموري` | `niflheim_x.core.agent.Agent.clear_memory` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت_تشات` | `niflheim_x.core.agent.Agent.chat` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت_تشات_تدفق` | `niflheim_x.core.agent.Agent.chat_stream` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت_تول` | `niflheim_x.core.agent.Agent.tool` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت_جلب_افيلابل_تولس` | `niflheim_x.core.agent.Agent.get_available_tools` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت_جلب_كونفيرساتيون_هيستوري` | `niflheim_x.core.agent.Agent.get_conversation_history` | دالة |
| `نيفلهيم_كس_كور_اجينت_اجينت_ريجيستير_تول` | `niflheim_x.core.agent.Agent.register_tool` | دالة |
| `نيفلهيم_كس_كور_تولس_تول` | `niflheim_x.core.tools.Tool` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_2` | `niflheim_x.core.tools.tool` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_إلى_انثروبيك_فورمات` | `niflheim_x.core.tools.Tool.to_anthropic_format` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_إلى_وبيني_فورمات` | `niflheim_x.core.tools.Tool.to_openai_format` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_ريجيستري` | `niflheim_x.core.tools.ToolRegistry` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_ريجيستري_جلب_انثروبيك_تولس` | `niflheim_x.core.tools.ToolRegistry.get_anthropic_tools` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_ريجيستري_جلب_تول` | `niflheim_x.core.tools.ToolRegistry.get_tool` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_ريجيستري_جلب_وبيني_تولس` | `niflheim_x.core.tools.ToolRegistry.get_openai_tools` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_ريجيستري_ريجيستير_تول` | `niflheim_x.core.tools.ToolRegistry.register_tool` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_ريجيستري_قائمة_تولس` | `niflheim_x.core.tools.ToolRegistry.list_tools` | دالة |
| `نيفلهيم_كس_كور_تولس_تول_ريجيستري_يكسيكوت_تول` | `niflheim_x.core.tools.ToolRegistry.execute_tool` | دالة |
| `نيفلهيم_كس_كور_تولس_جلب_كورينت_وقت` | `niflheim_x.core.tools.get_current_time` | دالة |
| `نيفلهيم_كس_كور_تولس_عشوائي_رقم` | `niflheim_x.core.tools.random_number` | دالة |
| `نيفلهيم_كس_كور_تولس_كالكولاتور` | `niflheim_x.core.tools.calculator` | دالة |
| `نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري` | `niflheim_x.core.memory.SQLiteMemory` | دالة |
| `نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_أضف_ميساج` | `niflheim_x.core.memory.SQLiteMemory.add_message` | دالة |
| `نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_أغلق` | `niflheim_x.core.memory.SQLiteMemory.close` | دالة |
| `نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_امسح_سيسيون` | `niflheim_x.core.memory.SQLiteMemory.clear_session` | دالة |
| `نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_جلب_سيسيون_عدد` | `niflheim_x.core.memory.SQLiteMemory.get_session_count` | دالة |
| `نيفلهيم_كس_كور_ميموري_SQ_ليت_ميموري_جلب_ميساجيس` | `niflheim_x.core.memory.SQLiteMemory.get_messages` | دالة |
| `نيفلهيم_كس_كور_ميموري_إنشاء_ميموري_باكيند` | `niflheim_x.core.memory.create_memory_backend` | دالة |
| `نيفلهيم_كس_كور_ميموري_فيكتور_ميموري` | `niflheim_x.core.memory.VectorMemory` | دالة |
| `نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_أضف_ميساج` | `niflheim_x.core.memory.VectorMemory.add_message` | دالة |
| `نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_امسح_سيسيون` | `niflheim_x.core.memory.VectorMemory.clear_session` | دالة |
| `نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_جلب_سيسيون_عدد` | `niflheim_x.core.memory.VectorMemory.get_session_count` | دالة |
| `نيفلهيم_كس_كور_ميموري_فيكتور_ميموري_جلب_ميساجيس` | `niflheim_x.core.memory.VectorMemory.get_messages` | دالة |
| `نيفلهيم_كس_كور_ميموري_قاموس_ميموري` | `niflheim_x.core.memory.DictMemory` | دالة |
| `نيفلهيم_كس_كور_ميموري_قاموس_ميموري_أضف_ميساج` | `niflheim_x.core.memory.DictMemory.add_message` | دالة |
| `نيفلهيم_كس_كور_ميموري_قاموس_ميموري_امسح_سيسيون` | `niflheim_x.core.memory.DictMemory.clear_session` | دالة |
| `نيفلهيم_كس_كور_ميموري_قاموس_ميموري_جلب_سيسيون_عدد` | `niflheim_x.core.memory.DictMemory.get_session_count` | دالة |
| `نيفلهيم_كس_كور_ميموري_قاموس_ميموري_جلب_ميساجيس` | `niflheim_x.core.memory.DictMemory.get_messages` | دالة |
| `نيفلهيم_كس_كور_ميموري_ميموري_باكيند` | `niflheim_x.core.memory.MemoryBackend` | دالة |
| `نيفلهيم_كس_كور_ميموري_ميموري_باكيند_أضف_ميساج` | `niflheim_x.core.memory.MemoryBackend.add_message` | دالة |
| `نيفلهيم_كس_كور_ميموري_ميموري_باكيند_امسح_سيسيون` | `niflheim_x.core.memory.MemoryBackend.clear_session` | دالة |
| `نيفلهيم_كس_كور_ميموري_ميموري_باكيند_جلب_سيسيون_عدد` | `niflheim_x.core.memory.MemoryBackend.get_session_count` | دالة |
| `نيفلهيم_كس_كور_ميموري_ميموري_باكيند_جلب_ميساجيس` | `niflheim_x.core.memory.MemoryBackend.get_messages` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور` | `niflheim_x.core.orchestrator.AgentOrchestrator` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_جلب_كونفيرساتيون_سوماري` | `niflheim_x.core.orchestrator.AgentOrchestrator.get_conversation_summary` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_ديسكوس` | `niflheim_x.core.orchestrator.AgentOrchestrator.discuss` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_كولابورات` | `niflheim_x.core.orchestrator.AgentOrchestrator.collaborate` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_موديرات_ديسكوسيون` | `niflheim_x.core.orchestrator.AgentOrchestrator.moderate_discussion` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_اجينت_ورتشيستراتور_يكسبورت_كونفيرساتيون` | `niflheim_x.core.orchestrator.AgentOrchestrator.export_conversation` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_ديبات_ورتشيستراتور` | `niflheim_x.core.orchestrator.DebateOrchestrator` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_ديبات_ورتشيستراتور_كوندوكت_ديبات` | `niflheim_x.core.orchestrator.DebateOrchestrator.conduct_debate` | دالة |
| `نيفلهيم_كس_كور_ورتشيستراتور_كونفيرساتيون_تورن` | `niflheim_x.core.orchestrator.ConversationTurn` | دالة |
| `نيفلهيم_كس_لمس_أساس_LLM_ادابتير` | `niflheim_x.llms.base.LLMAdapter` | دالة |
| `نيفلهيم_كس_لمس_أساس_LLM_ادابتير_تدفق_ريسبونس` | `niflheim_x.llms.base.LLMAdapter.stream_response` | دالة |
| `نيفلهيم_كس_لمس_أساس_LLM_ادابتير_جلب_موديل_معلومات` | `niflheim_x.llms.base.LLMAdapter.get_model_info` | دالة |
| `نيفلهيم_كس_لمس_أساس_LLM_ادابتير_جينيرات_ريسبونس` | `niflheim_x.llms.base.LLMAdapter.generate_response` | دالة |
| `نيفلهيم_كس_لمس_أساس_LLM_ادابتير_فاليدات_كونيكتيون` | `niflheim_x.llms.base.LLMAdapter.validate_connection` | دالة |
| `نيفلهيم_كس_لمس_انثروبيك_انثروبيك_ادابتير` | `niflheim_x.llms.anthropic.AnthropicAdapter` | دالة |
| `نيفلهيم_كس_لمس_انثروبيك_انثروبيك_ادابتير_تدفق_ريسبونس` | `niflheim_x.llms.anthropic.AnthropicAdapter.stream_response` | دالة |
| `نيفلهيم_كس_لمس_انثروبيك_انثروبيك_ادابتير_جينيرات_ريسبونس` | `niflheim_x.llms.anthropic.AnthropicAdapter.generate_response` | دالة |
| `نيفلهيم_كس_لمس_وبيني_افتح_AI_ادابتير` | `niflheim_x.llms.openai.OpenAIAdapter` | دالة |
| `نيفلهيم_كس_لمس_وبيني_افتح_AI_ادابتير_تدفق_ريسبونس` | `niflheim_x.llms.openai.OpenAIAdapter.stream_response` | دالة |
| `نيفلهيم_كس_لمس_وبيني_افتح_AI_ادابتير_جينيرات_ريسبونس` | `niflheim_x.llms.openai.OpenAIAdapter.generate_response` | دالة |
| `نيفلهيم_كس_كور_أنواع_ميساج_رول_TOOL` | `niflheim_x.core.types.MessageRole.TOOL` | ثابت |
| `نيفلهيم_كس_كور_أنواع_ميساج_رول_USER` | `niflheim_x.core.types.MessageRole.USER` | ثابت |
| `نيفلهيم_كس_كور_أنواع_ميساج_رول_اسيستانت` | `niflheim_x.core.types.MessageRole.ASSISTANT` | ثابت |
| `نيفلهيم_كس_كور_أنواع_ميساج_رول_سيستيم` | `niflheim_x.core.types.MessageRole.SYSTEM` | ثابت |
