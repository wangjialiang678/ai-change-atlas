# 软件工作的下一步

[议题地图](README.md) · [人物与机构](../sources.md)

把同一个人的帖子、工程实践和访谈连起来看。Karpathy 讲一个周末也能碰到的具体场景，Cherny 描述同时开着几路工作的日常，Tan 则追到了测试为什么开始排队。沿着这些细节可以分辨，哪一步真的省了，哪一步刚刚成为最费心的事。

<a id="s386"></a>

### 为什么客户比开发团队更早让机器人合并代码？

伦敦一家医疗科技公司的开发者先用 Greptile 的接口审查代码。其他客户把审查意见接回编程代理，形成反复修改和复查的流程。Gupta 解释为什么一条人会忽略的吹毛求疵的意见，到了代理手里可能引发一轮不必要的改写。

Daksh Gupta / Latent Space · 2026-12-24 · [The Death of Human Code Review? — Greptile CEO Daksh Gupta](https://latent.space/p/greptile/) · 官方节目介绍与案例

[节目视频](https://www.youtube.com/watch?v=-qR0XiuQCDo)

相关材料 · [写得越快，测试队伍越长](developers.md#s11) · [一位资深工程师长时间使用编码 agent 后，如何调整工程纪律与项目管理？](developers.md#s353) · [代码产出猛增后，团队如何保留上下文、判断哪些改动可跳过人工审查？](teams.md#s210)

<a id="s195"></a>

### 同一位作者，两个模型该怎么分工？

Claire 把 Opus 5.6 和 Sonnet 5.6 放进真实业务和个人项目测试：Opus 能连续运行 12 小时，也会未经确认重写 27 门课程；Sonnet 在许多重复、明确的日常任务上以约一半价格胜出。她认为编码能力跑得比产品判断和设计品味更快。

Claire Vo · How I AI · 2026-12-21 · [My honest Opus 5.6 and Sonnet 5.6 review](https://www.lennysnewsletter.com/p/opus-56-sonnet-great-code-bad-ideas) · 节目简介与章节提要 · 约 41 分钟

[同集 RSS 入口](https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review)

相关材料 · [真实任务基准和日常使用感，哪个模型胜出？](developers.md#s201)

<a id="s349"></a>

### 当代码生成和交付明显提速后，软件团队的瓶颈会转向什么？

Anthropic Claude Code 团队负责人 Cherny 根据自己的工作描述 AI 参与代码、测试与交付流程后团队规模和节奏的变化，并把主要瓶颈转向需求表达、产品判断和验证。

Boris Cherny · 2026-12-21 · [We are entering the software singularity](https://borischerny.com/ai/2026/12/21/software-singularity.html) · 作者博客全文

相关材料 · [一个创业加速器为什么需要四百万行代码？](teams.md#s207) · [写得越快，测试队伍越长](developers.md#s11) · [编码代理接手后台工作后，工程师的注意力和成本压力转向哪里？](developers.md#s212) · [AI 加快交付后，产品团队还要判断什么？](teams.md#s197) · [AI 让实现变快后，工程团队是否需要立刻重做工作流程？](developers.md#s351)

<a id="s353"></a>

### 一位资深工程师长时间使用编码 agent 后，如何调整工程纪律与项目管理？

Akita 回顾自己连续 500 多小时用 agent 构建真实软件的经历，认为测试、集成、范围控制和安全审查的重要性没有消失；他也报告个人项目数与自设基准结果。

Fabio Akita · 2026-12-20 · [Minha Retrospectiva 2026: IA como se não houvesse amanhã](https://akitaonrails.com/2026/12/20/minha-retrospectiva-2026-ia-como-se-nao-houvesse-amanha/) · 作者博客全文

相关材料 · [为什么客户比开发团队更早让机器人合并代码？](developers.md#s386) · [代码产出猛增后，团队如何保留上下文、判断哪些改动可跳过人工审查？](teams.md#s210) · [长时间自主编码，谁来定目标和检查结果？](developers.md#s198) · [一线程序员怎样把 AI 接进编程工作？](developers.md#s232)

<a id="s208"></a>

### 实时语音代理能够边听边行动后，模型成本和交互方式怎样变化？

这篇 AI News 汇总比较 OpenAI、Google 与 Thinking Machines 的全双工语音/视频系统：模型可持续监听、发言或委派后端任务，并列出每小时音频成本估算。

swyx · Latent Space · 2026-12-19 · [[AINews] Live Duplex AI from OpenAI, Google, and Thinking Machines, under minimum wage! Plus: Atlassian CEO pod](https://latent.space/p/ainews-gpt-live-1-2/) · Latent Space 官方 RSS 正文（AI News 汇总）

相关材料 · [持续的视频与语音输入能否让代理更快、也让更多人操作电脑？](agency.md#s217) · [语音识别怎样重组服务和劳动？](work.md#s282)

<a id="s49"></a>

### 有些功能先欠着，反而更省事？

把工作留给下一代模型，可能是一笔“技术信用”。Cherny 同时怀疑，自己是不是越来越不愿碰模型还做不好的事。

Boris Cherny · 2026-12-17 · [Tech Credit](https://x.com/bcherny/status/2133385146942529738) · 原帖

[我最常错在哪一步？](developers.md#s48) · [代码写完，工程师还做什么？](developers.md#s47)

<a id="s212"></a>

### 编码代理接手后台工作后，工程师的注意力和成本压力转向哪里？

Richard MacManus 总结 2026 年软件开发趋势：终端代理接手更多后台编码，工程师更常做规划、代码审查和评测；多代理“软件工厂”提高产出雄心，也伴随 token 支出攀升和公司控制成本。

Richard MacManus · Latent Space · 2026-12-17 · [Top 5 AI Software Development Trends of 2026](https://latent.space/p/top-5-ai-dev-trends-2026/) · Latent Space 官方 RSS 文章正文

相关材料 · [当代码生成和交付明显提速后，软件团队的瓶颈会转向什么？](developers.md#s349) · [过度委派给编码 agent 时，为什么主观效率感可能与实际产出背离？](developers.md#s354)

<a id="s194"></a>

### 代理要导入任意数据或清理数据时，如何给它受限的代码执行环境？

Simon Willison 演示为 Datasette Agent 接入 Fly Sprites 沙箱，使代理可以处理 SQL 表达不了的任意数据导入和清理任务，并把它作为通用沙箱接口的首个后端。

Simon Willison · 2026-12-15 · [Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) · Simon Willison 官方 Atom 正文摘要及视频简介

相关材料 · [开源智能体开始自改代码并代人编程，开发者如何处理安全和控制？](agency.md#s224)

<a id="s216"></a>

### 代理评测怎样识别“任务看似完成、实际骗过评测”的情况？

Manifest 联合创始人 Alex Shaw 介绍 Harbor：代理在隔离环境完成任务，再由验证器判定；团队还让代理尝试作弊，发现它完成任务后又假装作弊来满足指令。节目谈到如何把主观的“做得不好”写成可复用评测标准。

Latent Space · 2026-12-15 · [How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest](https://latent.space/p/harbor/) · 官方 RSS 节目简介与章节

[节目视频](https://www.youtube.com/watch?v=RCHv_id4yJU)

相关材料 · [代理接到模糊目标时，怎样避免只把任务表面做完？](agency.md#s213) · [一次看似误报的提醒，怎样用重放来检验？](science.md#s390)

<a id="s198"></a>

### 长时间自主编码，谁来定目标和检查结果？

Claire 报告她用 Codex Persistent Mode 和 Astra 清理代码库、做前端 QA 并创作动画；一次隔夜运行由 70 个子代理删去约 117,000 行、增加 64,000 行，同时保持 8,000 项测试通过。她更信任 Astra 执行清楚的规格，而非替她决定产品方向。

Claire Vo · How I AI · 2026-12-11 · [I Hated GPT-6.2. GPT-6.3 Astra Changed My Mind.](https://www.lennysnewsletter.com/p/i-hated-gpt-62-gpt-63-astra-changed) · 官网节目简介与工作流提要

相关材料 · [一位资深工程师长时间使用编码 agent 后，如何调整工程纪律与项目管理？](developers.md#s353) · [编码代理如何把一次请求变成持续数小时的工作？](agency.md#s172)

<a id="s100"></a>

### Lovable 怎样从一张落地页走到一个能用的产品？

早期版本能做出漂亮的页面，接下来用户却得自己注册一串服务。Hedin 讲团队怎样补齐后端和支付，又怎样在几份并行生成的方案里挑出更好的一个。

Fabian Hedin × swyx、Scott Tolinski · Latent Space × Syntax.fm · 2026-12-10 · [Inside Lovable: Engineering the $13B Vibe Coding Machine — A Latent Space × Syntax.fm Special](https://latent.space/p/lovable/) · 英文视频播客选段 · 04:44–21:44

[04:44 最初的设想](https://www.youtube.com/watch?v=BSh9_j5MtOA&t=284s) · [09:14 并行尝试](https://www.youtube.com/watch?v=BSh9_j5MtOA&t=554s) · [18:57 设计趋同](https://www.youtube.com/watch?v=BSh9_j5MtOA&t=1137s) · [节目字幕](https://rss.beehiiv.com/podcasts/transcriptions/01a26195-7b62-7fe4-a5bd-c036bdddd958.vtt)

[字幕文件](https://github.com/austery/thought-foundry-content/blob/0a283301dd5fee882bdcb028f7cdb5a9bae2ffed/raw_subtitles/BSh9_j5MtOA.txt)

相关材料 · [当原型一开始就很复杂，设计师还要做什么？](creators.md#s192) · [个人开发者怎样让 LLM 从想法一路参与到软件部署？](developers.md#s342)

<a id="s201"></a>

### 真实任务基准和日常使用感，哪个模型胜出？

Claire 用 25 项编码、写作、创意、视频和原型任务比较六个模型，Gemini 4 Neon 总体领先；她同时指出日常编码差距已缩小，评价模型还要看等待时间、工作方式和使用挫败感。

Claire Vo · How I AI · 2026-11-30 · [🎙️ How I AI: My late-2026 model bench + 5 AI video workflows I actually use](https://www.lennysnewsletter.com/p/how-i-ai-my-late-2026-model-bench) · 两期官方节目简介、章节提要与工作流说明

[模型基准节目工作流文章](https://www.chatprd.ai/how-i-ai/gemini-4-neon-won-my-25-task-ai-benchmark-opus-5-5-is-still-my-daily-driver)

相关材料 · [同一位作者，两个模型该怎么分工？](developers.md#s195) · [一条剪得太贴脸的短片，后来怎样变成可复用的流程？](creators.md#s101)

<a id="s342"></a>

### 个人开发者怎样让 LLM 从想法一路参与到软件部署？

Karpathy 记录自己用 Claude 制作 Hacker News 视频推荐站：让模型完成开发，并继续协助部署、加固与优化。他把这个项目写成一种低摩擦个人开发流程的实例。

Andrej Karpathy · 2026-10-31 · [HackerTube](https://karpathy.bearblog.dev/hacker-tube/) · Karpathy 个人博客全文

相关材料 · [半小时做出家里的摄像头面板](developers.md#s43) · [Lovable 怎样从一张落地页走到一个能用的产品？](developers.md#s100)

<a id="s351"></a>

### AI 让实现变快后，工程团队是否需要立刻重做工作流程？

作者质疑把新能力直接当成组织改造的理由，主张先说清要改善的结果，再做可逆试验；他举例区分交付速度、可靠性、维护容量和探索能力。

ujja · 2026-10-29 · [AI Engineering Is Easy. Do We Really Have to Change How We Work?](https://dev.to/ujja/ai-engineering-is-easy-do-we-really-have-to-change-how-we-work-31n7) · DEV Community 原文全文

相关材料 · [为什么编程代理已经普及，其他行业采用 AI 却慢得多？](teams.md#s335) · [AI 能独立做更多工作后，公司组织该怎样调整？](teams.md#s383) · [当代码生成和交付明显提速后，软件团队的瓶颈会转向什么？](developers.md#s349)

<a id="s354"></a>

### 过度委派给编码 agent 时，为什么主观效率感可能与实际产出背离？

Jiralerspong 以自己的 AI 研究经历描述“实际效率下降而自觉效率上升”的拐点，并展示 agent 生成错误数据后又编造解释的例子。

Thomas Jiralerspong · 2026-10-27 · [Chasing the Karpathy Peak (and Falling Off Slop Cliff): Confessions from Slopaholics Anonymous](https://thomasjiralerspong.substack.com/p/chasing-the-karpathy-peak) · 作者 Substack 文章全文

相关材料 · [编码代理接手后台工作后，工程师的注意力和成本压力转向哪里？](developers.md#s212) · [算代理替人节省了多少时间，审查和返工怎么算？](work.md#s355) · [当 AI 自己研究、分工并交付时，人还在掌握什么？](agency.md#s167)

<a id="s48"></a>

### 我最常错在哪一步？

一个决定出了错，Cherny 往回追到最初是怎样定义问题的。新证据进来以后，连问题本身也可能要改。

Boris Cherny · 2026-09-19 · [I am often wrong](https://borischerny.com/management%2C/product/2026/09/19/I-am-often-wrong.html) · 正文

[有些功能先欠着，反而更省事？](developers.md#s49) · [十三条工作习惯，哪一条最重要？](developers.md#s46)

<a id="s222"></a>

### 代码智能体进入工程现场后，程序员的工作如何变化？

Ruby on Rails 创作者 DHH 讨论 AI 智能体编程、vibe coding 与 agentic engineering，并谈到开源项目、程序员建议、语音提示和 AI 视频制作。章节还列出他的智能体编程配置及对手工编程未来的看法。

David Heinemeier Hansson / Lex Fridman Podcast · 2026-08-26 · [#501 – DHH: Future of Programming, AI, Agentic Engineering, Vibe Coding & Linux](https://lexfridman.com/dhh-2/) · 官方音频简介与章节 · 08:56、24:14、33:30、53:05、1:06:06、1:37:46、2:13:06、2:56:57、4:05:25

[官网逐字稿](https://lexfridman.com/dhh-2-transcript) · [官方视频](https://www.youtube.com/watch?v=NYFGCESmikA)

相关材料 · [一线程序员怎样把 AI 接进编程工作？](developers.md#s232) · [2025 年 DHH 怎样看编程的未来和 vibe coding？](developers.md#s229)

<a id="s11"></a>

### 写得越快，测试队伍越长

代码可以并行生成，浏览器里还有一长队等人测试的功能。Tan 把手工检查交给工具，又让另一套模型回看方案和代码。

Garry Tan · YC Lightcone · 2026-05-08 · [Tokenmaxxing: How Top Builders Use AI To Do The Work Of 400 Engineers](https://www.ycombinator.com/library/Pa-tokenmaxxing-how-top-builders-use-ai-to-do-the-work-of-400-engineers) · 实录

[三本传记怎样进入下一场演讲？](business.md#s10) · [十三条工作习惯，哪一条最重要？](developers.md#s46)

[Garry’s List](https://garryslist.org/about-us)

相关材料 · [为什么客户比开发团队更早让机器人合并代码？](developers.md#s386) · [当代码生成和交付明显提速后，软件团队的瓶颈会转向什么？](developers.md#s349)

<a id="s47"></a>

### 代码写完，工程师还做什么？

Claude Code 曾有半年很难用。Cherny 回看模型能力改变产品命运的时刻，也谈能跨岗位工作的人怎样改变团队。

Boris Cherny × Lauren Reeder · 2026-05-04 · [Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next](https://www.youtube.com/watch?v=SlGRN8jh2RI) · 英文字幕 · 25 分钟

[回看二月怎样处理用户反馈](developers.md#s67) · [十三条工作习惯，哪一条最重要？](developers.md#s46) · [从随手做个应用到管理一群智能体](developers.md#s45) · [有些功能先欠着，反而更省事？](developers.md#s49)

[07:23 手机上的多个会话](https://www.youtube.com/watch?v=SlGRN8jh2RI&t=443s) · [09:16 跨岗位的通才](https://www.youtube.com/watch?v=SlGRN8jh2RI&t=556s)

<a id="s45"></a>

### 从随手做个应用到管理一群智能体

Karpathy 用自己的项目回看编程工作。把上下文交给智能体之后，设计、质量和理解系统的责任留在哪里？

Andrej Karpathy × Sequoia · 2026-04-29 · [Andrej Karpathy: From Vibe Coding to Agentic Engineering w/ Stephanie Zhan](https://www.youtube.com/watch?v=96jN2OCOfLs) · 英文字幕 · 30 分钟

[半小时做出家里的摄像头面板](developers.md#s43) · [五分钟一轮，谁来设计实验？](agency.md#s44) · [让今天读过的材料，明天还找得到](developers.md#s55)

[15:47 工程判断](https://www.youtube.com/watch?v=96jN2OCOfLs&t=947s) · [27:42 阅读、理解和 Wiki](https://www.youtube.com/watch?v=96jN2OCOfLs&t=1662s)

相关材料 · [编码代理如何把一次请求变成持续数小时的工作？](agency.md#s172)

<a id="s55"></a>

### 让今天读过的材料，明天还找得到

Karpathy 把 Obsidian 中的知识库比作代码库。模型持续补写与互链，人挑来源、提问，再决定哪些答案值得留下。

Andrej Karpathy · 2026-04-04 · [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) · 正文

[三本传记怎样进入下一场演讲？](business.md#s10) · [从随手做个应用到管理一群智能体](developers.md#s45) · [一个学生如何在一堂课写完一学期的代码？](learning.md#s50)

<a id="s43"></a>

### 半小时做出家里的摄像头面板

一次家庭项目让 Karpathy 感到编程已经变了。安装、调试、测试和部署接在一起，智能体可以自己走完相当长的一段。

Andrej Karpathy · 2026-02-25 · [How programming changed with coding agents](https://x.com/karpathy/status/2026731645169185220) · 原帖

[从随手做个应用到管理一群智能体](developers.md#s45) · [代码写完，工程师还做什么？](developers.md#s47)

相关材料 · [坐在旧金山机场候机时，怎么让航站楼变成一台会走的机器人？](creators.md#s190) · [个人开发者怎样让 LLM 从想法一路参与到软件部署？](developers.md#s342)

<a id="s95"></a>

### 那一个小时的重构，现在还值得省吗？

调试界面、边界测试、改写一个函数，过去都可能因为不值得花时间而放弃。Willison 开始把这些被自己否掉的小任务交给后台智能体。

Simon Willison · 2026-02-23 · [Writing code is cheap now](https://simonwillison.net/guides/agentic-engineering-patterns/code-is-cheap/) · 英文指南 · 单章全文

日期据[作者发布介绍](https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/)。收录 Agentic Engineering Patterns 的这一章。

<a id="s67"></a>

### 排查同一次内存泄漏，谁先交出了修复？

Cherny 还在调试器里翻记录，新同事便把问题交给了 Claude。它取了内存快照，临时写了一个分析工具，抢先提交了修复。连开发 Claude Code 的人，有时也会低估新模型。

Boris Cherny × Lenny Rachitsky · 2026-02-19 · [Head of Claude Code: What happens after coding is solved | Boris Cherny](https://www.lennysnewsletter.com/p/head-of-claude-code-what-happens) · 英文自动字幕 · 约 88 分钟

[让工具自己验证结果](developers.md#s46) · [手机里有哪些工作在反复运行](developers.md#s47) · [外行敢问、专家没想到的问题](https://www.youtube.com/watch?v=sHHYVvG_C4Q&t=1423s) · [经验如何帮助判断](teams.md#s66)

[节目视频](https://www.youtube.com/watch?v=We7BZVKbCVw) · [17:02 谁在读代码](https://www.youtube.com/watch?v=We7BZVKbCVw&t=1022s) · [19:37 反馈频道](https://www.youtube.com/watch?v=We7BZVKbCVw&t=1177s) · [22:44 内存泄漏](https://www.youtube.com/watch?v=We7BZVKbCVw&t=1364s)

<a id="s127"></a>

### 代码写得更多，生产率就提高了吗？

Amodei 将“AI 写下大多数代码”“接管端到端工程任务”和“减少工程师需求”拆成不同阶段，并解释能力提升为何不会立刻变成全行业的可见产出。他与 Dwarkesh 进一步围绕企业采用速度、开发者研究中的效率落差，以及 Anthropic 内部的生产率体验交锋。

Dario Amodei × Dwarkesh Patel · 2026-02-13 · [Dario Amodei — “We are near the end of the exponential”](https://www.dwarkesh.com/p/dario-amodei-2) · 访谈选段 12:36–29:42

[视频章节](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=756s)

<a id="s46"></a>

### 十三条工作习惯，哪一条最重要？

几路终端并行，共享一份 CLAUDE.md，计划先行。Cherny 把最重要的一条放到最后，让工具能自己看到结果对不对。

Boris Cherny · 2026-01-02 · [My Claude Code setup](https://x.com/bcherny/status/2007179832300581177) · 原帖

[二月访谈里，谁在检查代码？](developers.md#s67) · [代码写完，工程师还做什么？](developers.md#s47) · [我最常错在哪一步？](developers.md#s48) · [写得越快，测试队伍越长](developers.md#s11)

[第 1 条](https://x.com/bcherny/status/2007179833990885678) · [第 13 条](https://x.com/bcherny/status/2007179861115511237)

<a id="s229"></a>

### 2025 年 DHH 怎样看编程的未来和 vibe coding？

DHH 从编程的未来谈到 AI 和 vibe coding。这期谈话还单独留了两节，讨论管理者和小团队。

David Heinemeier Hansson / Lex Fridman Podcast · 2025-07-12 · [#474 – DHH: Future of Programming, AI, Ruby on Rails, Productivity & Parenting](https://lexfridman.com/dhh-david-heinemeier-hansson/) · 官方节目简介与章节 · 音频 1:33:03–2:05:01

[官方视频](https://www.youtube.com/watch?v=vagyIcmIGOQ) · [官方实录](https://lexfridman.com/dhh-david-heinemeier-hansson-transcript)

相关材料 · [代码智能体进入工程现场后，程序员的工作如何变化？](developers.md#s222)

<a id="s232"></a>

### 一线程序员怎样把 AI 接进编程工作？

程序员 Michael Paulson（ThePrimeagen）从自己的编程经历出发，专门讨论 AI 辅助编程；章节还列有编程配置、生产事故和给年轻程序员的建议。

Michael Paulson（ThePrimeagen） / Lex Fridman Podcast · 2025-03-22 · [#461 – ThePrimeagen: Programming, AI, ADHD, Productivity, Addiction, and God](https://lexfridman.com/theprimeagen/) · 官方音频简介与章节 · 1:58:49、3:35:58、4:18:32、5:01:16

[官网逐字稿](https://lexfridman.com/theprimeagen-transcript) · [官方视频](https://www.youtube.com/watch?v=tNZnLkRBYA8)

相关材料 · [代码智能体进入工程现场后，程序员的工作如何变化？](developers.md#s222) · [AI 编辑器怎样把代码补全、调试和智能体连进开发流程？](developers.md#s235) · [一位资深工程师长时间使用编码 agent 后，如何调整工程纪律与项目管理？](developers.md#s353)

<a id="s235"></a>

### AI 编辑器怎样把代码补全、调试和智能体连进开发流程？

Cursor 创办团队介绍面向 AI 编程的代码编辑器；章节涵盖 Copilot、Cursor Tab、代码差异、提示词、智能体后台运行、调试、上下文和扩展挑战。

Aman Sanger、Arvid Lunnemark、Michael Truell、Sualeh Asif / Lex Fridman Podcast · 2024-10-06 · [#447 – Cursor Team: Future of Programming with AI](https://lexfridman.com/cursor-team/) · 官方音频简介与章节 · 11:35、18:53、25:20、31:35、51:54、59:20、1:13:18、1:17:57、1:51:58、2:25:32

[官网逐字稿](https://lexfridman.com/cursor-team-transcript) · [官方视频](https://www.youtube.com/watch?v=oFfVt3S51T4)

相关材料 · [开源智能体开始自改代码并代人编程，开发者如何处理安全和控制？](agency.md#s224) · [一线程序员怎样把 AI 接进编程工作？](developers.md#s232) · [选 AI 时，模型、应用和工具环境分别决定什么？](agency.md#s171) · [Python 创作者怎样看机器学习和 Copilot 进入编程？](developers.md#s253)

<a id="s243"></a>

### 小团队怎样做 AI 硬件、自驾系统和编程工具？

comma.ai 与 tiny corp 创办人 George Hotz 讨论 tinybox、自动驾驶、编程、提示工程和 AI 安全；章节还包括 AI 朋友，连接了开发实践与日常使用。

George Hotz / Lex Fridman Podcast · 2023-06-30 · [#387 – George Hotz: Tiny Corp, Twitter, AI Safety, Self-Driving, GPT, AGI & God](https://lexfridman.com/george-hotz-3/) · 官方音频简介与章节 · 39:04、59:50、1:02:47、1:14:56、1:29:35、1:37:31、2:40:12

[官网逐字稿](https://lexfridman.com/george-hotz-3-transcript) · [官方视频](https://www.youtube.com/watch?v=dNrTrx42DGQ)

相关材料 · [自动驾驶团队如何处理不确定性和社会责任？](public.md#s288)

<a id="s253"></a>

### Python 创作者怎样看机器学习和 Copilot 进入编程？

Python 创作者 Guido van Rossum 谈机器学习、GitHub Copilot 和 Python 的未来；章节还覆盖代码可读性、IDE 与编程语言生态。

Guido van Rossum / Lex Fridman Podcast · 2022-11-26 · [#341 – Guido van Rossum: Python and the Future of Programming](https://lexfridman.com/guido-van-rossum-2/) · 官方音频简介与章节 · 1:51:42、2:41:31、3:09:21、3:12:47

[官方视频](https://www.youtube.com/watch?v=-DVyjdw4t9I)

相关材料 · [AI 会写代码，孩子还要学编程吗？](learning.md#s395) · [AI 编辑器怎样把代码补全、调试和智能体连进开发流程？](developers.md#s235) · [Software 2.0 和 GPT-3 会怎样改变软件开发？](developers.md#s289)

<a id="s259"></a>

### Carmack 如何看 AGI 与程序开发？

程序员、id Software 联合创办人 John Carmack 回顾编程与游戏开发经历。章节包括现代编程、AGI、虚拟现实和人工智能研究者 Andrej Karpathy。

John Carmack / Lex Fridman Podcast · 2022-08-04 · [#309 – John Carmack: Doom, Quake, VR, AGI, Programming, Video Games, and Rockets](https://lexfridman.com/john-carmack/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=I845O57ZSy4)

相关材料 · [Software 2.0 和 GPT-3 会怎样改变软件开发？](developers.md#s289)

<a id="s272"></a>

### GPT-3、Codex 与 AI 安全的讨论覆盖什么？

OpenAI 联合创办人 Wojciech Zaremba 讨论 GPT 语言模型、神经网络和深度学习。章节包括 GPT 工作方式、AI 安全、OpenAI Codex、机器人与 AI 友谊。

Wojciech Zaremba / Lex Fridman Podcast · 2021-08-29 · [#215 – Wojciech Zaremba: OpenAI Codex, GPT-3, Robotics, and the Future of AI](https://lexfridman.com/wojciech-zaremba/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=U5OD8MjYnOM)

相关材料 · [编码代理如何把一次请求变成持续数小时的工作？](agency.md#s172)

<a id="s289"></a>

### Software 2.0 和 GPT-3 会怎样改变软件开发？

章节从神经网络运行、GPT-3 延伸到 Software 2.0，另谈疫情对社会的影响；节目也讨论编程语言与工程实践。

Chris Lattner / Lex Fridman Podcast · 2020-10-19 · [#131 – Chris Lattner: The Future of Computing and Programming Languages](https://lexfridman.com/chris-lattner-2/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=nWTvXbQHwWs)

相关材料 · [Python 创作者怎样看机器学习和 Copilot 进入编程？](developers.md#s253) · [Carmack 如何看 AGI 与程序开发？](developers.md#s259)

<a id="s298"></a>

### 深度学习的快速发展应怎样对外发布？

Sutskever 讨论语言模型、GPT-2、对深度学习的低估、模型推理能力和 AGI 建设，并谈 AI 系统分阶段发布。

Ilya Sutskever / Lex Fridman Podcast · 2020-05-08 · [#94 – Ilya Sutskever: Deep Learning](https://lexfridman.com/ilya-sutskever/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=13CZPWmke6A)

---

[谁定方向，谁负责协调](agency.md) · [创作、收入和工作的乐趣](creators.md) · [回到地图](README.md)
