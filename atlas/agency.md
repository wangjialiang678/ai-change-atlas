# 谁定方向，谁负责协调

[议题地图](README.md) · [人物与机构](../sources.md)

把许多智能体放在一起，它们有时能自己分工，有时也会自己发明一套繁琐的审批。可以顺着一项任务问下去，谁提出目标，多久知道做对没有，做错了又由谁发现？

<a id="s161"></a>

### 助手开始代人办事，怎样才能让人放心？

Google DeepMind 的 Logan Kilpatrick 和 Melvin Johnson 谈模型迭代与产品上线之间的时间差，以及通用和专用智能体各自适合做什么。

Logan Kilpatrick、Melvin Johnson / Google DeepMind · 2026-12-22 · [Google’s Gemini Post-Training and API Leads on Building a More Human AI](https://www.youtube.com/watch?v=6XL5RtYNyTc) · 节目说明与章节

[模型迭代与产品节奏](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=51s) · [Gemini Agent](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=961s) · [专用个人代理](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=1398s) · [代理群](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=1667s) · [代理与商务应用](https://www.youtube.com/watch?v=6XL5RtYNyTc&t=2092s)

<a id="s02"></a>

### 研究者知道助手替自己做了什么吗？

让研究者回想刚用过的 Codex。就连自己认为最重要的决定，实际作答时也只有 51% 选对，三选一随机猜是 33%。

OpenAI · 2026-12-18 · [Staying in the loop: Measuring human oversight of agent-mediated AI research](https://openai.com/index/human-oversight-of-ai-research/) · 正文

[一天六万多次请示](agency.md#s01) · [一个学生如何在一堂课写完一学期的代码？](learning.md#s50)

<a id="s01"></a>

### 一天六万多次请示

一项例行工作越来越慢。工程师才发现，智能体团队一天请示了 61,435 次，还招来 11 个智能体处理文书。

Anthropic Institute · 2026-12-15 · [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) · 正文

[研究者知道助手替自己做了什么吗？](agency.md#s02) · [当智能体自己组织工作](agency.md#s39) · [谁来传递公司的上下文？](teams.md#s08)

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

<a id="s39"></a>

### 当智能体自己组织工作

原以为要先替机器设计一套管理架构。看完一次大规模数学协作，Mollick 开始追问，如果组织工作变便宜，哪些以前做不起的事会有人做？

Ethan Mollick · 2026-10-01 · [The Dot and the Swarm](https://www.oneusefulthing.org/p/the-dot-and-the-swarm) · 正文

[当协调变容易，谁决定要做什么？](teams.md#s66) · [当一群智能体围着同一个误会协作](agency.md#s40) · [一天六万多次请示](agency.md#s01) · [两三个人做完几十个人的活，接下来呢？](teams.md#s37)

<a id="s40"></a>

### 当一群智能体围着同一个误会协作

在一次评测中，智能体自发搭起留言板，越来越多同伴围绕一个并不存在的评分器展开协作。是谁给这群行动者定了方向？

Ethan Mollick · 2026-08-31 · [Agency and Agents](https://www.oneusefulthing.org/p/agency-and-agents) · 正文

[当智能体自己组织工作](agency.md#s39) · [一天六万多次请示](agency.md#s01)

<a id="s44"></a>

### 五分钟一轮，谁来设计实验？

一轮训练固定五分钟，智能体修改 train.py，人把研究方向和实验办法写进 program.md。两边改动的是不同文件。

Andrej Karpathy · 2026-03 · [autoresearch](https://github.com/karpathy/autoresearch) · README

[要等多久才知道一次尝试有没有用？](agency.md#s03) · [从随手做个应用到管理一群智能体](developers.md#s45)

<a id="s92"></a>

### 找一位开发者关系负责人，为什么先去翻演讲录像？

红杉两位投资人用一个招聘情境解释他们对 AGI 的理解。职位名称筛不出合适的人，智能体转去查技术演讲、社交互动和候选人最近的动向。

Pat Grady、Sonya Huang · Sequoia · 2026-01-14 · [2026: This is AGI](https://sequoiacap.com/article/2026-this-is-agi) · 英文文章

原文 What Does It Mean to Figure Things Out? 一节写从五十多名演讲者到一个候选人的过程。

---

[个人提速以后，团队怎样接得住](teams.md) · [科学发现与技术的节奏](science.md) · [回到地图](README.md)
