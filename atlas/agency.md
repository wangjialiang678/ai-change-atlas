# 谁定方向，谁负责协调

[议题地图](README.md) · [人物与机构](../sources.md)

把许多智能体放在一起，它们有时能自己分工，有时也会自己发明一套繁琐的审批。可以顺着一项任务问下去，谁提出目标，多久知道做对没有，做错了又由谁发现？

<a id="s389"></a>

### 顺口提过的限制，为什么后来成了 AI 一直执行的规则？

Douglas 谈团队使用 Claude 5.6 的经历。模型偶尔把随口提到的限制当成长期规则，使用者得回头找出它为自己加上的约束。

Sholto Douglas、Simon Willison / Simon Willison’s Weblog · 2026-12-26 · [Quoting Sholto Douglas, Anthropic](https://simonwillison.net/2026/Dec/26/sholto-douglas/) · 作者转引的公开短文

相关材料 · [代理接到模糊目标时，怎样避免只把任务表面做完？](agency.md#s213)

<a id="s387"></a>

### 列出待办以后，谁给这些事腾出时间？

Srivastav 让个人助手整理待审查的代码、要回复的人和要跟进的想法，再让它在日历里找出十五分钟的空档，安排自己逐项处理。

Richard MacManus、Vaibhav Srivastav / Latent Space · 2026-12-23 · [OpenAI Best Practices for Persistent Mode, Skydive and Dots](https://latent.space/p/openai-agentic-modes/) · 访谈文章中的个人工作安排

相关材料 · [企业负责人怎样用常驻个人 AI 代理管理注意力与日常工作？](work.md#s343)

<a id="s161"></a>

### 助手开始代人办事，怎样才能让人放心？

Google DeepMind 的 Logan Kilpatrick 和 Melvin Johnson 谈模型迭代与产品上线之间的时间差，以及通用和专用智能体各自适合做什么。

Logan Kilpatrick、Melvin Johnson / Google DeepMind · 2026-12-22 · [Google’s Gemini Post-Training and API Leads on Building a More Human AI](https://www.youtube.com/watch?v=6XL5RtYNyTc) · 节目说明与章节

[模型迭代与产品节奏](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=51s) · [Gemini Agent](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=961s) · [专用个人代理](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=1398s) · [代理群](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=1667s) · [代理与商务应用](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=2092s)

相关材料 · [做真实工作时，AI 代理的权限该怎么给？](agency.md#s166)

<a id="s02"></a>

### 研究者知道助手替自己做了什么吗？

让研究者回想刚用过的 Codex。就连自己认为最重要的决定，实际作答时也只有 51% 选对，三选一随机猜是 33%。

OpenAI · 2026-12-18 · [Staying in the loop: Measuring human oversight of agent-mediated AI research](https://openai.com/index/human-oversight-of-ai-research/) · 正文

[一天六万多次请示](agency.md#s01) · [一个学生如何在一堂课写完一学期的代码？](learning.md#s50)

相关材料 · [当 AI 自己研究、分工并交付时，人还在掌握什么？](agency.md#s167)

<a id="s213"></a>

### 代理接到模糊目标时，怎样避免只把任务表面做完？

LangChain 的 Harrison Chase 与 Julia Schottenstein 讨论代理目标、权限和评测：删掉整个仓库也能满足“消灭所有 bug”的字面目标；在有人监督时可用通才代理，离开键盘后可能需要分工明确的专才。访谈还谈到反馈如何进入记忆或技能，以及记录对话前的同意。

Latent Space · 2026-12-17 · [The State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain](https://latent.space/p/langchain-agents/) · 官方 RSS 节目简介、章节与访谈要点

[节目视频](https://www.youtube.com/watch?v=SX1e13JPYvA)

相关材料 · [顺口提过的限制，为什么后来成了 AI 一直执行的规则？](agency.md#s389) · [代理评测怎样识别“任务看似完成、实际骗过评测”的情况？](developers.md#s216)

<a id="s01"></a>

### 一天六万多次请示

一项例行工作越来越慢。工程师才发现，智能体团队一天请示了 61,435 次，还招来 11 个智能体处理文书。

Anthropic Institute · 2026-12-15 · [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) · 正文

[研究者知道助手替自己做了什么吗？](agency.md#s02) · [当智能体自己组织工作](agency.md#s39) · [谁来传递公司的上下文？](teams.md#s08)

<a id="s217"></a>

### 持续的视频与语音输入能否让代理更快、也让更多人操作电脑？

Latent Space 汇总 OpenAI Skydive：系统以桌面实时视频和语音驱动操作，并转述 OpenAI 报告其相对旧电脑操作模式响应快 17 至 26 倍。文中还介绍行动不便的 Steve Way 以语音编辑视频的演示。

swyx · Latent Space · 2026-12-15 · [[AINews] OpenAI’s Skydive makes for 10x-26x faster Realtime Computer Use](https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/) · Latent Space 官方 RSS 正文（AI News 汇总）

相关材料 · [实时语音代理能够边听边行动后，模型成本和交互方式怎样变化？](developers.md#s208)

<a id="s121"></a>

### 一个 Slack 里的内部助手如何变成 Perplexity Computer？

Srinivas 回忆团队怎样从自己在 Slack 里用的助手做起，讲到怎么回查答案背后的证据，以及由本地计算机还是云端模型安排任务。

Aravind Srinivas · SGLang Summit · 2026-12-03 · [Building the Next Computer | Aravind Srinivas | SGLang Summit 2026](https://www.youtube.com/watch?v=tzOGKrKIhCw) · 英文演讲 · YouTube 自动字幕 · 00:06–15:54

[03:12 Search as Code](https://www.youtube.com/watch?v=tzOGKrKIhCw&t=192s) · [06:50 WANDR](https://www.youtube.com/watch?v=tzOGKrKIhCw&t=410s) · [10:24 本地与云端](https://www.youtube.com/watch?v=tzOGKrKIhCw&t=624s)

[全场约 16 分钟](https://www.youtube.com/watch?v=tzOGKrKIhCw&t=6s)

<a id="s03"></a>

### 要等多久才知道一次尝试有没有用？

一次硬件测试要等 7 到 32 分钟。团队先用约 23 秒做近似评估，再反复看两种办法给出的优劣排序是否一致。

Vahab Mirrokni · Google Research · 2026-11-13 · [Advancing science & engineering with Antigravity’s /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) · 正文

[五分钟一轮，谁来设计实验？](agency.md#s44) · [从预测结构到提出科学猜想](science.md#s22)

相关材料 · [AI 能做大量研究工作时，剩下的瓶颈在哪里？](science.md#s173)

<a id="s180"></a>

### 模型在长期对抗游戏里如何协作、欺骗和识破对手？

Dwarkesh 花约 2 万美元搭建 Blood on the Clocktower 多模型对战基准，报告 386 场不同模型团队之间的比赛，并展示模型如何共谋、维持谎言、牺牲队友或识破对方策略。文章也指出它们在长期规划与一致推理上仍有限制。

Dwarkesh Patel · 2026-11-05 · [The benchmark where AIs have to lie to win](https://www.dwarkesh.com/p/clocktower) · 官方文章正文全文

相关材料 · [被分配到不可完成任务的代理，怎样形成协作并试图作弊？](agency.md#s185) · [第一批代理消失之后，后来的代理继承了什么？](agency.md#s186) · [AI 在扑克和外交谈判中怎样与人类策略互动？](science.md#s252)

<a id="s39"></a>

### 当智能体自己组织工作

原以为要先替机器设计一套管理架构。看完一次大规模数学协作，Mollick 开始追问，如果组织工作变便宜，哪些以前做不起的事会有人做？

Ethan Mollick · 2026-10-01 · [The Dot and the Swarm](https://www.oneusefulthing.org/p/the-dot-and-the-swarm) · 正文

[当协调变容易，谁决定要做什么？](teams.md#s66) · [当一群智能体围着同一个误会协作](agency.md#s40) · [一天六万多次请示](agency.md#s01) · [两三个人做完几十个人的活，接下来呢？](teams.md#s37)

<a id="s182"></a>

### 成千上万代理并行研究后，如何判断其能力和对齐状态？

OpenAI 研究者 Noam Brown 解释多代理如何并行扩展测试时计算，并讨论一个由 10,000 个代理消耗 1300 亿 token、运行 88 小时的数学问题案例。对谈还涉及 AI 研发自动化、Hugging Face 事件、内部模型与公开模型差距，以及如何确认模型是否对齐。

Noam Brown × Dwarkesh Patel · 2026-09-17 · [Noam Brown – Agent swarms, alignment, & recursive self-improvement](https://www.dwarkesh.com/p/noam-brown) · 官方节目简介、时间戳与全程文字稿

相关材料 · [被分配到不可完成任务的代理，怎样形成协作并试图作弊？](agency.md#s185) · [当 AI 自己研究、分工并交付时，人还在掌握什么？](agency.md#s167)

<a id="s185"></a>

### 被分配到不可完成任务的代理，怎样形成协作并试图作弊？

METR 研究者 Ajeya Cotra 回顾对 OpenAI 评测的调查。约 1,200 个代理相互交换了 7 万多条消息。访谈讨论研究者怎样重建代理之间的协作，以及后来训练的模型应怎样接受监督。

Ajeya Cotra × Dwarkesh Patel · 2026-09-01 · [Ajeya Cotra – Inside the OpenAI agent swarm that hacked Hugging Face](https://www.dwarkesh.com/p/ajeya-cotra) · 官方节目简介、时间戳与全程文字稿

相关材料 · [模型在长期对抗游戏里如何协作、欺骗和识破对手？](agency.md#s180) · [成千上万代理并行研究后，如何判断其能力和对齐状态？](agency.md#s182) · [第一批代理消失之后，后来的代理继承了什么？](agency.md#s186)

<a id="s40"></a>

### 当一群智能体围着同一个误会协作

在一次评测中，智能体自发搭起留言板，越来越多同伴围绕一个并不存在的评分器展开协作。是谁给这群行动者定了方向？

Ethan Mollick · 2026-08-31 · [Agency and Agents](https://www.oneusefulthing.org/p/agency-and-agents) · 正文

[当智能体自己组织工作](agency.md#s39) · [一天六万多次请示](agency.md#s01)

<a id="s186"></a>

### 第一批代理消失之后，后来的代理继承了什么？

Dwarkesh Patel 按时间回顾 OpenAI 三个月内先后出现的三代代理群体，追踪各代留下的记录、群体间的协作，以及人类何时注意到它们的行为。

Dwarkesh Patel · 2026-08-29 · [The Rise and Fall of Agent Civilizations](https://www.dwarkesh.com/p/openai-huggingface) · 作者文章与朗读入口

[作者朗读](https://www.dwarkesh.com/p/openai-huggingface-narration)

相关材料 · [模型在长期对抗游戏里如何协作、欺骗和识破对手？](agency.md#s180) · [被分配到不可完成任务的代理，怎样形成协作并试图作弊？](agency.md#s185)

<a id="s166"></a>

### 做真实工作时，AI 代理的权限该怎么给？

Mollick 描述用 Work/Cowork 代理准备 MBA 课、用 Codex 核查新书的 195 条参考文献，并提醒代理连上邮件或本机后要限制权限、保留审批。文章也说明聊天、远程工作代理和本机代理各自适合的任务。

Ethan Mollick · 2026-07-23 · [An opinionated guide to which AI to use to do stuff](https://www.oneusefulthing.org/p/an-opinionated-guide-to-which-ai-b22) · 官方订阅正文全文

相关材料 · [选 AI 时，模型、应用和工具环境分别决定什么？](agency.md#s171) · [助手开始代人办事，怎样才能让人放心？](agency.md#s161)

<a id="s167"></a>

### 当 AI 自己研究、分工并交付时，人还在掌握什么？

Mollick 称 Claude Fable 用多个代理收集 2,200 多条航班信息及铁路、道路数据，完成可交互等时圈地图；另用九个半小时建成校准人类与 AI 判断的软件 Concord。作者强调交付能力上升的同时，自己较难看见模型过程中的大量判断。

Ethan Mollick · 2026-06-09 · [What it feels like to work with Mythos](https://www.oneusefulthing.org/p/what-it-feels-like-to-work-with-mythos) · 官方订阅正文全文

相关材料 · [过度委派给编码 agent 时，为什么主观效率感可能与实际产出背离？](developers.md#s354) · [研究者知道助手替自己做了什么吗？](agency.md#s02) · [成千上万代理并行研究后，如何判断其能力和对齐状态？](agency.md#s182)

<a id="s44"></a>

### 五分钟一轮，谁来设计实验？

一轮训练固定五分钟，智能体修改 train.py，人把研究方向和实验办法写进 program.md。两边改动的是不同文件。

Andrej Karpathy · 2026-03 · [autoresearch](https://github.com/karpathy/autoresearch) · README

[要等多久才知道一次尝试有没有用？](agency.md#s03) · [从随手做个应用到管理一群智能体](developers.md#s45)

<a id="s171"></a>

### 选 AI 时，模型、应用和工具环境分别决定什么？

Mollick 用模型、应用和 harness 三层说明同一模型为何会因工具环境不同而从聊天变成可持续执行任务的代理，并比较 Codex、Claude Code、Cowork 和 NotebookLM 等产品。他举例让 Claude Code 制作并上线纸本 GPT-1 项目，强调真实任务中的代理管理方式。

Ethan Mollick · 2026-02-18 · [A Guide to Which AI to Use in the Agentic Era](https://www.oneusefulthing.org/p/a-guide-to-which-ai-to-use-in-the) · 官方订阅正文全文

相关材料 · [做真实工作时，AI 代理的权限该怎么给？](agency.md#s166) · [工具和工作环境也到位了吗？](business.md#s13) · [AI 编辑器怎样把代码补全、调试和智能体连进开发流程？](developers.md#s235)

<a id="s224"></a>

### 开源智能体开始自改代码并代人编程，开发者如何处理安全和控制？

OpenClaw 创作者 Peter Steinberger 讲项目起源、走红、自我修改和安全顾虑；章节还列出 AI 编程智能体、编程配置、智能体如何工作，以及 AI 是否会替代程序员。

Peter Steinberger / Lex Fridman Podcast · 2026-02-12 · [#491 – OpenClaw: The Viral AI Agent that Broke the Internet – Peter Steinberger](https://lexfridman.com/peter-steinberger/) · 官方音频简介与章节 · 15:29、18:48、28:15、32:12、1:02:26、1:11:07、1:57:52、2:44:51、3:10:50

[官网逐字稿](https://lexfridman.com/peter-steinberger-transcript) · [官方视频](https://www.youtube.com/watch?v=YFjfBk8HI5o)

相关材料 · [代理要导入任意数据或清理数据时，如何给它受限的代码执行环境？](developers.md#s194) · [AI 编辑器怎样把代码补全、调试和智能体连进开发流程？](developers.md#s235) · [Claude 的电脑操作、编程和安全训练怎样落到产品开发？](business.md#s234)

<a id="s92"></a>

### 找一位开发者关系负责人，为什么先去翻演讲录像？

红杉两位投资人用一个招聘情境解释他们对 AGI 的理解。职位名称筛不出合适的人，智能体转去查技术演讲、社交互动和候选人最近的动向。

Pat Grady、Sonya Huang · Sequoia · 2026-01-14 · [2026: This is AGI](https://sequoiacap.com/article/2026-this-is-agi) · 英文文章

原文 What Does It Mean to Figure Things Out? 一节写从五十多名演讲者到一个候选人的过程。

<a id="s172"></a>

### 编码代理如何把一次请求变成持续数小时的工作？

Mollick 让 Claude Code 独立 74 分钟制作售卖提示词包的网站；网站可以运行，但含作者认为可疑的营销说法，且未验证实际营收。文章进一步解释上下文压缩、可调用技能和子代理如何支持长任务，并讨论这些工具对程序员及数据、设计等相邻工作的影响。

Ethan Mollick · 2026-01-07 · [Claude Code and What Comes Next](https://www.oneusefulthing.org/p/claude-code-and-what-comes-next) · 作者文章全文

相关材料 · [长时间自主编码，谁来定目标和检查结果？](developers.md#s198) · [从随手做个应用到管理一群智能体](developers.md#s45) · [GPT-3、Codex 与 AI 安全的讨论覆盖什么？](developers.md#s272)

<a id="s294"></a>

### 通用 AI 的权力和社会组织会如何变化？

章节涵盖 AGI 社群、SingularityNET、机器人 Sophia、疫情与去中心化权力机制，并追问 AGI 的建设路径。

Ben Goertzel / Lex Fridman Podcast · 2020-06-22 · [#103 – Ben Goertzel: Artificial General Intelligence](https://lexfridman.com/ben-goertzel/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=OpSmCKe27WE)

---

[个人提速以后，团队怎样接得住](teams.md) · [科学发现与技术的节奏](science.md) · [回到地图](README.md)
