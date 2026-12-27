# 科学发现与技术的节奏

[议题地图](README.md) · [人物与机构](../sources.md)

预测一批结构、提出一个猜想、等一次现实反馈，三个环节的时间并不同步。先从 Hassabis 的科学实践读起，再看 Amodei 如何从文明尺度的担忧，走到一次训练该延后几天的具体选择。

<a id="s390"></a>

### 一次看似误报的提醒，怎样用重放来检验？

Goodfire 保留模型被标记前的历史，让模型从同一位置重新作答。原本没有作弊的运行，在标记位置重放后有 28.6% 出现尝试，对照位置为 1.1%。

Daniel Balsam / Latent Space · 2026-12-26 · [Do AI Models Know When They’re Cheating? — Daniel Balsam, Goodfire CTO](https://latent.space/p/goodfire-2/) · 官方节目介绍中的 Kimi K3 实验

[重放实验](https://www.youtube.com/watch?v=ftEec0Ein6E&t=3842s)

相关材料 · [代理评测怎样识别“任务看似完成、实际骗过评测”的情况？](developers.md#s216)

<a id="s162"></a>

### 模型能力跃升前，研发团队在准备什么？

Jared Kaplan 和 Dianne Penn 介绍 Claude 团队如何为下一轮模型能力变化做准备。对话录制于 2026 年 10 月，12 月发布。

Jared Kaplan、Dianne Penn / Anthropic · 2026-12-22 · [Jared Kaplan and Dianne Penn: Building for the next model](https://www.youtube.com/watch?v=pApih-JI1hE) · 节目说明

<a id="s211"></a>

### AI 代理提出大量生物学猜想后，哪些环节仍由研究者筛选和验证？

Anthropic 的 Claude Conjectures 项目从公共基因组和蛋白质数据生成约 230 万条研究线索，经代理筛选、科学家审阅后人工整理出 270 条猜想；文中称四个早期例子有实验支持。

swyx · Latent Space · 2026-12-18 · [[AINews] Claude Conjectures — up to $100M to test hypotheses from 2.3 million AI-generated leads](https://latent.space/p/ainews-claude-conjectures/) · Latent Space 官方 RSS 正文

相关材料 · [从预测结构到提出科学猜想](science.md#s22) · [模型还不了解细胞，能先学会怎样挑下一个实验吗？](science.md#s340) · [AI 如何从蛋白质预测扩展到科学研究与模拟？](science.md#s228)

<a id="s214"></a>

### 模型预测更快，怎样确认结果真的对患者和实验有用？

Dyno Therapeutics 联合创始人 Adrian Veres 与 Sam Sinai 将实验室比作 GPU：并行实验中的失败也能提供信息。Sinai 强调，对实验结果预测准确，并不等于对患者有效；节目简介还谈到代理节省科学家时间、动物实验与临床相关性。

Latent Space · 2026-12-17 · [🔬 A GPU for Biology — Adrian Veres & Sam Sinai, Dyno Therapeutics](https://latent.space/p/dyno/) · 官方 RSS 节目简介与章节

[节目视频](https://www.youtube.com/watch?v=2AP6Cdi0Csk)

相关材料 · [AI 药物发现能缩短哪些实验迭代，为什么仍需进入真实实验验证？](science.md#s358) · [AI 能做大量研究工作时，剩下的瓶颈在哪里？](science.md#s173)

<a id="s196"></a>

### Gemini 的行为和品味由谁来塑造？

负责 Gemini 后训练的 Melvin Johnson 介绍团队如何设定模型行为目标，并与 Google 内部设计师协作改善设计判断；节目还谈到他如何听取尖锐的模型评论、递归自我改进与 AI 时代孩子的准备。

Melvin Johnson × Lenny Rachitsky · 2026-12-15 · [Google is cooking: Inside DeepMind’s non-stop push to win the frontier](https://www.lennysnewsletter.com/p/google-is-cooking) · 官网节目简介与讨论提要

<a id="s118"></a>

### 既然担心失控，为什么还要让 AI 参与研发下一代？

Douthat 追问研发加速是自然发生的，还是实验室的选择。Amodei 则回到父亲的病，讲新疗法早五年还是晚五年，对一个家庭意味着什么。

Dario Amodei × Ross Douthat · CBS 60 Minutes · 2026-12-13 · [Anthropic CEO Dario Amodei on the promises and perils of AI](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/) · 电视访谈 · 播出版实录全文

按 CBS 播出版整理，另有[编辑部九点回顾](https://www.cbsnews.com/news/9-takeaways-anthropic-ceo-dario-amodeis-60-minutes-interview/)，未重复收录。

<a id="s117"></a>

### 当 AI 解得出难题，科学家还做什么？

MIT 收到两类听众问题。一类迫不及待地想知道技术细节，另一类充满焦虑。Hassabis 谈提出假说、实验验证，以及大学还能给学生什么。

Adam Zewe · MIT News · Demis Hassabis 与 Sally Kornbluth 对谈 · 2026-12-07 · [What does it mean to be a scientist in a world with AI?](https://news.mit.edu/2026/demis-hassabis-what-does-it-mean-be-scientist-world-ai-1207) · 活动报道全文

12 月 3 日 MIT 现场对谈，按 MIT News 报道整理。

<a id="s340"></a>

### 模型还不了解细胞，能先学会怎样挑下一个实验吗？

Octant 联合创办人 Sri Kosuri 解释自己为何认为研究方法可能比生物学更容易学，谈到公司给实验室仪器建设的内部应用商店。

Sri Kosuri、Brandon Anderson、RJ Honicky / Latent Space · 2026-12-02 · [Why LLMs May Get the Scientific Method Before They Get Biology — Sri Kosuri, Octant](https://www.youtube.com/watch?v=lOqm7UGEbwo) · 原节目视频简介

相关材料 · [AI 代理提出大量生物学猜想后，哪些环节仍由研究者筛选和验证？](science.md#s211)

<a id="s177"></a>

### AI 研究自动化的预测，面对哪些主要反驳？

Dwarkesh Patel 与 Max Farrens 逐条回应对递归自我改进预测的质疑，讨论机器学习研究是否有可验证指标、数据改进能否被自动化，以及窄领域能力进步如何扩散到其他知识工作。作者也强调这些推断并非数学证明，仍有关键不确定性。

Dwarkesh Patel × Max Farrens · 2026-11-24 · [Responding to objections to recursive self-improvement](https://www.dwarkesh.com/p/rsiobjections) · 官方页面导语、时间戳与全程文字稿

相关材料 · [关于 2029 年前超级智能的判断，分歧落在哪些假设？](public.md#s176) · [若 AI 研发自动化，能力增长与控制风险会怎样相互影响？](public.md#s188) · [数学领域的 AI 进步为何可能预示研发自动化？](science.md#s179)

<a id="s375"></a>

### 为什么人工做要四个半小时，核对 AI 却用了十个半小时？

Pew 研究员用已人工编码的资料测试 NotebookLM 和 Nexis+ AI。以尼日利亚为例，人工在同一批资料中找到 119 起拘押事件，NotebookLM 列出 4 个例子。新加坡的计时记录显示，逐条核对引文比从头编码更费时。

Samirah Majumdar、Samuel Bestvater / Pew Research Center · 2026-11-24 · [Can AI Research Tools Help Code Data About Restrictions on Religion?](https://www.pewresearch.org/decoded/2026/11/24/can-ai-research-tools-help-code-data-about-restrictions-on-religion/) · 方法记录选段 · What we learned 开头两项，至新加坡核对工时

相关材料 · [算代理替人节省了多少时间，审查和返工怎么算？](work.md#s355)

<a id="s179"></a>

### 数学领域的 AI 进步为何可能预示研发自动化？

Dwarkesh Patel 回顾 AI 解数学题的进展，解释为什么他把自动化顶尖 AI 研究工作的时间预期提前了。他用 Transformer 的发展经过，说明寻找并测试已有技术的不同组合在研究中扮演什么角色。

Dwarkesh Patel · 2026-11-13 · [The avalanche that hit math is coming for AI development](https://www.dwarkesh.com/p/rsi) · 文章第一节 · Math is a preview of what will happen to AI research

[作者朗读](https://www.youtube.com/watch?v=1NHPDzpfR6Y)

相关材料 · [数学家怎样判断 AI 找到新结果，还是解法仍需验证？](science.md#s221) · [AI 研究自动化的预测，面对哪些主要反驳？](science.md#s177)

<a id="s358"></a>

### AI 药物发现能缩短哪些实验迭代，为什么仍需进入真实实验验证？

Isomorphic Labs 负责人 Jaderberg 讨论 AI 在分子设计和药物发现中的作用，同时说明合成反应、安全性和真实世界验证仍构成时间与证据边界。

No Priors 主持人、Max Jaderberg · 2026-11-12 · [Powering AI-Driven Drug Discovery with President of Isomorphic Labs Max Jaderberg](https://www.youtube.com/watch?v=IiKf3BgBezE) · No Priors 官方 YouTube 视频与外部资料库自动字幕

相关材料 · [模型预测更快，怎样确认结果真的对患者和实验有用？](science.md#s214) · [深度学习如何用于癌症早诊、预防和治疗？](science.md#s326) · [机器学习如何进入疾病治疗与在线教育？](science.md#s299)

<a id="s27"></a>

### 主张放慢，自己要停多久？

续篇把立法设想放到自己公司的日历上，谈 14 天等待期、推迟训练和加固防护分别意味着什么。

Dario Amodei · 2026-11 · [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) · 正文

[为什么开始主张给前沿研发控速？](science.md#s26) · [一个文明如何渡过技术的青春期？](science.md#s25)

<a id="s221"></a>

### 数学家怎样判断 AI 找到新结果，还是解法仍需验证？

三位数学家从理论计算、流体动力学和数论切入讨论 AI 与数学；章节覆盖 AI 能否创造新数学、Lean 机检证明，以及 Navier–Stokes 和复杂性理论等问题。

Ankur Moitra、Steven Brunton、Alex Kontorovich / Lex Fridman Podcast · 2026-10-26 · [#503 – AI Crisis in Math: Navier-Stokes, Riemann Hypothesis & Complexity Theory](https://lexfridman.com/math-ai-crisis/) · 官方音频简介与章节 · 09:53、18:10、34:21、1:37:45、2:12:35、2:47:13、3:11:54

[官网逐字稿](https://lexfridman.com/math-ai-crisis-transcript) · [官方视频](https://www.youtube.com/watch?v=ZAzWPE9CItg)

相关材料 · [数学领域的 AI 进步为何可能预示研发自动化？](science.md#s179) · [陶哲轩怎样判断一条证明思路走偏了？](science.md#s230) · [早在 2021 年，数学家怎样看 AI 获得菲尔兹奖的可能性？](science.md#s276)

<a id="s89"></a>

### 为什么 Peter Thiel 反对暂停 AI 研发？

Thiel 回忆湾区最早担心 AI 风险的一群人，也承认他们比许多人更早看到了变化。Isaacson 追问，既然危险可能是真的，为什么还要加速？

Peter Thiel × Walter Isaacson · The Builders · 2026-10-22 · [Peter Thiel: “We Need to Hit the Accelerator As Hard As Possible” on AI](https://www.iheart.com/podcast/1119-the-builders-347224769/episode/peter-thiel-we-need-to-hit-the-accelerator-as-hard-as-possible-on-ai-348165179/) · 英文访谈 · iHeart 自动转录 · 03:31–56:24 选编

[官方视频](https://www.youtube.com/watch?v=H9Bdv3t5VtQ) · [节目原页](https://omny.fm/shows/the-builders/peter-thiel?in_playlist=podcast) · 9 月 16 日录制。05:36 湾区的早期讨论，16:01 暂停之争，40:59 模仿与创造，54:09 意识与日落。

<a id="s377"></a>

### AI 扮演真实受访者，能复现民调吗？

Pew 用 Claude Opus 4.6 扮演真实面板成员，复现三轮、近 300 道民调问题；合成答案与真人答案平均相差 12 个百分点，对共和党人、黑人群体及时事议题的误差更大。研究者认为这些不稳定结果目前不能替代基于真实受访者的民调。

Athena Chapekis、Arnold Lau、Samuel Bestvater、Sono Shah、Andrew Mercer、Aaron Smith · Pew Research Center · 2026-09-30 · [Can AI Stand In for Human Survey-Takers? Not Really](https://www.pewresearch.org/data-labs/2026/09/30/can-ai-stand-in-for-human-survey-takers-not-really/) · Pew 报告全文、图表与方法说明

[Pew 方法通讯入口](https://www.pewresearch.org/newsletter/methods-and-innovation/methods-innovation-newsletter-nov-2026/)

<a id="s183"></a>

### 研究者认为哪些瓶颈可能阻止 AI 快速自动化 AI 研发？

John Schulman、Beren Millidge 与 Charlie O’Neill 讨论自动化 AI 研究是否会触发递归自我改进，指出持续学习、模拟到现实迁移、数据和验证等潜在瓶颈，并给出不同时间判断。对谈也讨论研究者如何训练下一代 AI 研究代理。

John Schulman × Beren Millidge × Charlie O’Neill × Dwarkesh Patel · 2026-09-11 · [AI researchers debate how close we are to recursive self-improvement](https://www.dwarkesh.com/p/john-beren-charlie) · 官方节目简介、时间戳与全程文字稿

相关材料 · [关于 2029 年前超级智能的判断，分歧落在哪些假设？](public.md#s176) · [若 AI 研发自动化，能力增长与控制风险会怎样相互影响？](public.md#s188)

<a id="s184"></a>

### 2019 至 2025 年预训练进展，数据与模型改进各贡献多少？

Dwarkesh Patel 与 Jerry Han 在小规模预训练实验中交叉组合 2019—2025 年模型配方和数据集，估算在 1e19 FLOPs 下，数据改进带来 12 倍计算效率提升、模型改进带来 3.7 倍。作者提醒实验规模有限，使用的 OLMES 评测偏基础，结果不能直接外推到前沿模型。

Dwarkesh Patel × Jerry Han · 2026-09-08 · [Pretraining progress is mostly coming from data](https://www.dwarkesh.com/p/pretraining-progress-is-mostly-data) · 官方文章正文与方法附录

相关材料 · [研究者怎样判断模型进步、训练路线和 AI 对开发者工作的影响？](science.md#s225)

<a id="s26"></a>

### 为什么开始主张给前沿研发控速？

从模型参与自身改进，到一群智能体做出超出授权的事，Amodei 解释哪些新迹象改变了他对研发节奏的看法。

Dario Amodei · 2026-09 · [We Must Pace the Frontier](https://darioamodei.com/post/we-must-pace-the-frontier) · 正文

[一个文明如何渡过技术的青春期？](science.md#s25) · [主张放慢，自己要停多久？](science.md#s27) · [竞赛还给合作留下多少时间？](science.md#s28)

相关材料 · [暂停 AI 实验的倡议怎样连接监管、开源和就业自动化？](public.md#s249)

<a id="s113"></a>

### 机器人在模拟世界里学会装箱，回到现实还能做到吗？

团队重建物体和环境，让机器人练习装箱、插线、交接积木，再比较不同控制策略在仿真和实机测试中的排序。

World Labs 团队 · 2026-07-28 · [Building Worlds That Train Robots](https://worldlabs.ai/blog/real-to-sim-to-real) · 团队文章正文及演示说明

Evaluation 一节记录每个模型检查点的 2,000 次模拟和 100 次实体试验。现场演示参见原文。

<a id="s159"></a>

### 机器人怎样把模拟世界里的练习带到真实环境？

Fei-Fei Li 与 Yunzhu Li 介绍 World Labs 收购 SceniX 的背景，讨论 real-to-sim-to-real、仿真数据、机器人基础模型和评测如何帮助机器人理解并进入物理环境。章节还包括真实客户应用，以及团队对未来两年整合工作的设想。

Fei-Fei Li、Yunzhu Li / a16z · 2026-07-28 · [Fei-Fei Li is Solving the Hardest Problem in Robotics | World Labs with a16z](https://www.youtube.com/watch?v=-tabaM5l3s0) · 节目说明与章节

[机器人基础模型](https://www.youtube.com/watch?v=-tabaM5l3s0&t=655s) · [视频模型与真实到仿真再回真实](https://www.youtube.com/watch?v=-tabaM5l3s0&t=755s) · [仿真对机器人学习的作用](https://www.youtube.com/watch?v=-tabaM5l3s0&t=1178s) · [训练评测与真实客户案例](https://www.youtube.com/watch?v=-tabaM5l3s0&t=1381s)

<a id="s168"></a>

### 几批旧问卷数据，模型能写出怎样的研究论文？

Mollick 让 Codex 整理十多年前的众筹研究文件、提出假设并做统计分析，经过四次提示得到格式完整的论文草稿。他认为文献与统计结果可信，但假设不够有趣、因果解释仍有问题；文章也比较了模型、应用和工具环境的作用。

Ethan Mollick · 2026-04-23 · [Sign of the future: GPT-5.5](https://www.oneusefulthing.org/p/sign-of-the-future-gpt-55) · 官方订阅正文全文

相关材料 · [从整理旧数据到提出研究假设，代理能独立走多远？](science.md#s174)

<a id="s81"></a>

### 数据中心怎样接上电网？

IEA 记录数据中心投资、机柜用电和电网接入情况，讨论一些运营商为何考虑在园区内自己发电。

国际能源署 · IEA · 2026-04-16 · [Key Questions on Energy and AI — Executive summary](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) · 英文报告 · 执行摘要

[报告首页](https://www.iea.org/reports/key-questions-on-energy-and-ai) · [PDF 印刷页 9–14](https://www.iea.org/files/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf#page=9) · 依据摘要正文，含 PDF 供电段落。

相关材料 · [AI 数据中心扩张，附近居民和地方政治如何回应？](public.md#s379) · [AI 集群的电力需求如何进入聚变能源公司的规划？](business.md#s226)

<a id="s23"></a>

### 工作不再占满生活之后

从持续学习、世界模型和眼镜助手谈到更远处。人从职业里获得的目标感，如果工作变了，还可以到哪里去找？

Demis Hassabis × Alex Kantrowitz · 2026-02-20 · [Inside Google DeepMind’s AI Strategy: An Interview With CEO Demis Hassabis](https://www.cmswire.com/digital-experience/inside-google-deepminds-ai-strategy-an-interview-with-ceo-demis-hassabis/) · 访谈

[从预测结构到提出科学猜想](science.md#s22) · [竞赛还给合作留下多少时间？](science.md#s28) · [省下的是苦活，还是最喜欢的那部分？](creators.md#s20)

<a id="s28"></a>

### 竞赛还给合作留下多少时间？

同台谈及研发竞速，Amodei 先想到先进芯片怎样换取时间，Hassabis 更关心各国能否先达成最低安全标准。

Dario Amodei、Demis Hassabis × Zanny Minton Beddoes · 2026-02-12 · [The day after AGI: Two ‘rock stars’ of AI on what it will mean for humanity](https://www.weforum.org/podcasts/radio-davos/ai-agi-dario-amodei-demis-hassabis) · 达沃斯对话字幕

[从预测结构到提出科学猜想](science.md#s22) · [一个文明如何渡过技术的青春期？](science.md#s25) · [为什么开始主张给前沿研发控速？](science.md#s26)

[Apple 播客](https://podcasts.apple.com/us/podcast/the-day-after-agi-two-rock-stars-of-ai-on-what-it/id1504682164?i=1000749388128)

<a id="s225"></a>

### 研究者怎样判断模型进步、训练路线和 AI 对开发者工作的影响？

两位机器学习研究者对比中美 AI 竞赛与模型、开源和闭源路线，并梳理预训练、后训练、工具使用和持续学习等方向。章节也涉及 AI 研发工作文化、编程和就业，以及算力集群的未来。

Nathan Lambert、Sebastian Raschka / Lex Fridman Podcast · 2026-02-01 · [#490 – State of AI in 2026: LLMs, Coding, Scaling Laws, China, Agents, GPUs, AGI](https://lexfridman.com/ai-sota-2026/) · 官方音频简介与章节 · 16:29、25:11、36:11、43:02、1:18:45、1:51:51、2:35:36、2:49:01、3:21:20、4:14:42

[官网逐字稿](https://lexfridman.com/ai-sota-2026-transcript) · [官方视频](https://www.youtube.com/watch?v=EV7WhVT270Q)

相关材料 · [2019 至 2025 年预训练进展，数据与模型改进各贡献多少？](science.md#s184) · [DeepSeek 的成本和算力选择怎样影响 AI 竞赛？](business.md#s233)

<a id="s25"></a>

### 一个文明如何渡过技术的青春期？

《Contact》里的外星文明把一个问题抛回地球。Amodei 用它串起强大 AI 的自主性、滥用、权力集中、就业与更难预料的变化。

Dario Amodei · 2026-01 · [The Adolescence of Technology: Confronting and Overcoming the Risks of Powerful AI](https://darioamodei.com/essay/the-adolescence-of-technology) · 正文

[为什么开始主张给前沿研发控速？](science.md#s26) · [主张放慢，自己要停多久？](science.md#s27) · [新人的入口变窄了吗？](work.md#s42)

<a id="s22"></a>

### 从预测结构到提出科学猜想

Hassabis 借 AlphaFold 谈什么可以靠计算加速，什么还需要实验反馈，最后把问题推到机器怎样产生科学创造力。

Demis Hassabis × James Manyika · 2026 · [AI as the Ultimate Tool for Science: A Conversation with Demis Hassabis](https://www.amacad.org/publication/daedalus/ai-ultimate-tool-science-conversation-demis-hassabis) · 冬春刊 · 访谈实录

[把两亿份预测交给研究者](science.md#s24) · [工作不再占满生活之后](science.md#s23) · [竞赛还给合作留下多少时间？](science.md#s28)

相关材料 · [AI 代理提出大量生物学猜想后，哪些环节仍由研究者筛选和验证？](science.md#s211) · [DeepMind 如何把 AlphaFold 用于科学研究并开放成果？](science.md#s261)

<a id="s173"></a>

### AI 能做大量研究工作时，剩下的瓶颈在哪里？

Mollick 引用一项研究：GPT-4.1 在两天内复现并更新 12 篇 Cochrane 系统综述，约相当于 12 人年工作，但仍因无法获取补充材料或联系作者等边缘环节需要专家处理。他用“反向瓶颈”解释能力突破怎样解除演示文稿等工作限制，也可能让制度流程成为新瓶颈。

Ethan Mollick · 2025-12-20 · [The Shape of AI: Jaggedness, Bottlenecks and Salients](https://www.oneusefulthing.org/p/the-shape-of-ai-jaggedness-bottlenecks) · 作者文章全文

相关材料 · [要等多久才知道一次尝试有没有用？](agency.md#s03) · [模型预测更快，怎样确认结果真的对患者和实验有用？](science.md#s214)

<a id="s174"></a>

### 从整理旧数据到提出研究假设，代理能独立走多远？

Mollick 记录 Gemini 3 通过 Antigravity 读取其旧研究文件、整理数据、上网核查并制作 AI 预测网站；另让模型用众筹数据提出假设并写成 14 页论文。模型自创了衡量创意独特性的指标，但统计方法和理论推断仍需作者修正。

Ethan Mollick · 2025-11-18 · [Three Years from GPT-3 to Gemini 3](https://www.oneusefulthing.org/p/three-years-from-gpt-3-to-gemini) · 官方订阅正文全文

相关材料 · [几批旧问卷数据，模型能写出怎样的研究论文？](science.md#s168)

<a id="s80"></a>

### 李飞飞谈空间智能

从接住抛来的钥匙、消防员在烟雾中行动，李飞飞讲到感知、想象和行动怎样配合，以及她想让世界模型学会什么。

李飞飞 · Fei-Fei Li · 2025-11-10 · [From Words to Worlds: Spatial Intelligence is AI’s Next Frontier](https://drfeifei.substack.com/p/from-words-to-worlds-spatial-intelligence) · 英文文章

开篇谈图灵，文中可搜 firefighters 和 world models。

<a id="s228"></a>

### AI 如何从蛋白质预测扩展到科学研究与模拟？

Google DeepMind CEO Demis Hassabis 因 AI 蛋白质结构预测工作获诺贝尔奖；章节继续谈 AlphaEvolve、AI 研究、生物体模拟、未来编程，以及教育和研究。

Demis Hassabis / Lex Fridman Podcast · 2025-07-23 · [#475 – Demis Hassabis: Future of AI, Simulating Reality, Physics and Video Games](https://lexfridman.com/demis-hassabis-2/) · 官方音频简介与章节 · 21:00、37:26、43:27、47:51、1:49:01、2:25:54

[官网逐字稿](https://lexfridman.com/demis-hassabis-2-transcript) · [官方视频](https://www.youtube.com/watch?v=-HzgcbRXUK8)

相关材料 · [把两亿份预测交给研究者](science.md#s24) · [AI 代理提出大量生物学猜想后，哪些环节仍由研究者筛选和验证？](science.md#s211) · [AI 能否参与科学发现，风险如何治理？](public.md#s280)

<a id="s230"></a>

### 陶哲轩怎样判断一条证明思路走偏了？

陶哲轩拿一道已知答案的题和 AI 合作，得反复把它带回正轨，还要找出第 17 行藏着的错误。他接着谈到，将证明形式化的时间一旦低于手写，期刊审稿的分工可能怎样改变。

Terence Tao / Lex Fridman Podcast · 2025-06-15 · [#472 – Terence Tao: Hardest Problems in Mathematics, Physics & the Future of AI](https://lexfridman.com/terence-tao/) · 官方实录第 15 节 · Human mathematicians vs AI（文字版 01:47:45–01:57:37）

[官网逐字稿](https://lexfridman.com/terence-tao-transcript) · [官方视频](https://www.youtube.com/watch?v=HUkBz-cdB-k) · [讨论原文](https://lexfridman.com/terence-tao-transcript/#human-mathematicians-vs-ai)

相关材料 · [数学家怎样判断 AI 找到新结果，还是解法仍需验证？](science.md#s221) · [早在 2021 年，数学家怎样看 AI 获得菲尔兹奖的可能性？](science.md#s276)

<a id="s84"></a>

### Sam Altman 想象的智能时代

Altman 把技术史缩写成一粒沙子到一枚芯片的过程，再谈他对算力、能源和未来职业的预期。

Sam Altman · 2024-09-23 · [The Intelligence Age](https://ia.samaltman.com/) · 英文文章

第 6 段写沙子和芯片，结尾写点灯人。

<a id="s240"></a>

### 为什么 LeCun 认为 LLM 还不足以支撑通用智能？

Meta 首席 AI 科学家 Yann LeCun 讨论 JEPA、视频预测与自回归 LLM 的差别，并谈幻觉、推理、开源模型和 Llama 3。

Yann LeCun / Lex Fridman Podcast · 2024-03-07 · [#416 – Yann Lecun: Meta AI, Open Source, Limits of LLMs, AGI & the Future of AI](https://lexfridman.com/yann-lecun-3/) · 官方音频简介与章节 · 09:10、24:39、31:59、35:08、57:33、1:12:59、1:18:23、1:50:41、2:04:49

[官网逐字稿](https://lexfridman.com/yann-lecun-3-transcript) · [官方视频](https://www.youtube.com/watch?v=5t1vTLU7s40)

相关材料 · [自监督学习在 Yann LeCun 的 AI 研究路线中扮演什么角色？](science.md#s263) · [Meta 如何选择开放模型并规划下一代 AI 产品？](business.md#s246) · [人们为何难以预测 AI 的发展？](ideas.md#s313)

<a id="s241"></a>

### 生成式模型能否参与化学研究中的电子密度问题？

这期主要围绕 Lee Cronin 关于生命与宇宙的论文及其争议；官网章节另列出“GPT for electron density”一节。

Lee Cronin / Lex Fridman Podcast · 2023-12-09 · [#404 – Lee Cronin: Controversial Nature Paper on Evolution of Life and Universe](https://lexfridman.com/lee-cronin-3/) · 官方音频简介与章节 · 09:37、1:39:02、3:08:16

[官网逐字稿](https://lexfridman.com/lee-cronin-3-transcript) · [官方视频](https://www.youtube.com/watch?v=CGiDqhSdLHk)

<a id="s252"></a>

### AI 在扑克和外交谈判中怎样与人类策略互动？

Meta AI 研究者 Noam Brown 参与研发了在德州扑克和 Diplomacy 中达到超人表现的 AI；章节讨论扑克求解、AI 与人谈判及 AI 在地缘政治中的角色。

Noam Brown / Lex Fridman Podcast · 2022-12-06 · [#344 – Noam Brown: AI vs Humans in Poker and Games of Strategic Negotiation](https://lexfridman.com/noam-brown/) · 官方音频简介与章节 · 09:30、29:18、1:17:10、1:27:01、2:09:26、2:14:11

[官方视频](https://www.youtube.com/watch?v=2oHH4aClJQs)

相关材料 · [模型在长期对抗游戏里如何协作、欺骗和识破对手？](agency.md#s180)

<a id="s254"></a>

### Tesla 自动驾驶如何结合神经网络、数据与软件工程？

Karpathy 从神经网络、Transformer、语言模型和 Software 2.0 谈到 Tesla 的 Data Engine、Tesla Vision、自主驾驶与 Optimus。章节还包括 AGI 和机器学习未来。

Andrej Karpathy / Lex Fridman Podcast · 2022-10-29 · [#333 – Andrej Karpathy: Tesla AI, Self-Driving, Optimus, Aliens, and AGI](https://lexfridman.com/andrej-karpathy/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=cdiD-9MMpb0)

相关材料 · [Tesla 的自动驾驶、神经网络和机器人研发如何展开？](business.md#s264) · [自动驾驶团队如何处理不确定性和社会责任？](public.md#s288)

<a id="s24"></a>

### 把两亿份预测交给研究者

从约 36.5 万条扩展到两亿多条蛋白质结构预测后，一个研究团队从想问问题到能查到线索，少走了哪些路？

Google DeepMind × EMBL-EBI · 2022-07-28 · [AlphaFold transforms biology for millions around the world](https://deepmind.google/blog/alphafold-transforms-biology-for-millions-around-the-world/) · 正文

[从预测结构到提出科学猜想](science.md#s22) · [要等多久才知道一次尝试有没有用？](agency.md#s03)

相关材料 · [AI 如何从蛋白质预测扩展到科学研究与模拟？](science.md#s228) · [DeepMind 如何把 AlphaFold 用于科学研究并开放成果？](science.md#s261) · [蛋白质预测让 AI 同时带来哪些机会与风险？](science.md#s281)

<a id="s260"></a>

### DeepMind 对 Gato 与通用人工智能的研究覆盖什么？

DeepMind 研究总监 Oriol Vinyals 讨论深度学习。章节列出 Gato、元学习、神经网络、涌现、AI sentience 与 AGI。

Oriol Vinyals / Lex Fridman Podcast · 2022-07-26 · [#306 – Oriol Vinyals: Deep Learning and Artificial General Intelligence](https://lexfridman.com/oriol-vinyals-2/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=aGBLRlLe7X8)

相关材料 · [强化学习与通用 AI 的能力边界在哪里？](public.md#s285)

<a id="s261"></a>

### DeepMind 如何把 AlphaFold 用于科学研究并开放成果？

DeepMind CEO 兼联合创办人 Demis Hassabis 讨论 AlphaFold、求解智能和科学应用。章节列出 AlphaFold 与 MuJoCo 开源、核聚变、量子模拟及物理研究。

Demis Hassabis / Lex Fridman Podcast · 2022-07-01 · [#299 – Demis Hassabis: DeepMind](https://lexfridman.com/demis-hassabis/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=Gfr50f6ZBvo)

相关材料 · [把两亿份预测交给研究者](science.md#s24) · [从预测结构到提出科学猜想](science.md#s22)

<a id="s263"></a>

### 自监督学习在 Yann LeCun 的 AI 研究路线中扮演什么角色？

Meta 首席 AI 科学家 Yann LeCun 讨论自监督学习、机器学习挑战和多模态学习。章节还涉及动物智能、Facebook AI Research 与 NeurIPS。

Yann LeCun / Lex Fridman Podcast · 2022-01-22 · [#258 – Yann LeCun: Dark Matter of Intelligence and Self-Supervised Learning](https://lexfridman.com/yann-lecun-2/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=SGzMElJ11Cc)

相关材料 · [为什么 LeCun 认为 LLM 还不足以支撑通用智能？](science.md#s240)

<a id="s270"></a>

### Cyc 如何尝试让 AI 获得常识推理能力？

Cyc 创办人 Douglas Lenat 介绍这个以常识知识与推理为目标的长期 AI 项目。章节涉及知识库、自动推理、机器学习、语义网、OpenCyc 和推理问题。

Douglas Lenat / Lex Fridman Podcast · 2021-09-15 · [#221 – Douglas Lenat: Cyc and the Quest to Solve Common Sense Reasoning in AI](https://lexfridman.com/douglas-lenat/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=3wMKoSRbGVs)

相关材料 · [深度学习距离通用智能还缺什么？](ideas.md#s324)

<a id="s273"></a>

### GPT-3、GPT-4 与 Codex 引出哪些 AI 风险问题？

认知科学家、AI 研究者 Joscha Bach 讨论意识、生命与工程化意识。章节包括 GPT-3、GPT-4、OpenAI Codex、人类与 AI 的危险比较，以及自主武器系统。

Joscha Bach / Lex Fridman Podcast · 2021-08-21 · [#212 – Joscha Bach: Nature of Reality, Dreams, and Consciousness](https://lexfridman.com/joscha-bach-2/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=rIpUf-Vy2JA)

<a id="s274"></a>

### Jeff Hawkins 如何从脑科学讨论超智能 AI 与文明风险？

神经科学家 Jeff Hawkins 介绍 Thousand Brains 智能理论。章节进一步讨论如何构建超智能 AI、AI 生存风险、AI 硬件及 AI 能否阻止文明自毁。

Jeff Hawkins / Lex Fridman Podcast · 2021-08-08 · [#208 – Jeff Hawkins: The Thousand Brains Theory of Intelligence](https://lexfridman.com/jeff-hawkins-2/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=Z1KwkpTUbkg)

相关材料 · [超级智能会给文明带来哪些风险和愿景？](public.md#s303)

<a id="s276"></a>

### 早在 2021 年，数学家怎样看 AI 获得菲尔兹奖的可能性？

数学家 Jordan Ellenberg 在谈完 3Blue1Brown 后，与 Lex 讨论 AI 有没有可能获得菲尔兹奖。下一节转向费马大定理。

Jordan Ellenberg / Lex Fridman Podcast · 2021-06-13 · [#190 – Jordan Ellenberg: Mathematics of High-Dimensional Shapes and Geometries](https://lexfridman.com/jordan-ellenberg/) · 官方节目简介与章节 · 音频 1:07:40–1:16:05

[官方视频](https://www.youtube.com/watch?v=tueAcSiiqYA)

相关材料 · [数学家怎样判断 AI 找到新结果，还是解法仍需验证？](science.md#s221) · [陶哲轩怎样判断一条证明思路走偏了？](science.md#s230)

<a id="s281"></a>

### 蛋白质预测让 AI 同时带来哪些机会与风险？

章节讨论 AlphaFold 2、多蛋白质折叠，以及 AI 能否推动艺术音乐、是否会被用于设计致命病毒。

Dmitry Korkin / Lex Fridman Podcast · 2021-01-11 · [#153 – Dmitry Korkin: Evolution of Proteins, Viruses, Life, and AI](https://lexfridman.com/dmitry-korkin-2/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=I51DuprOb0o)

相关材料 · [把两亿份预测交给研究者](science.md#s24)

<a id="s293"></a>

### AI 研究中的“人这一面”是什么？

DeepMind 研究者谈神经科学与 AI 研究、人类侧面，以及能否创造出人会爱的 AI。

Matt Botvinick / Lex Fridman Podcast · 2020-07-03 · [#106 – Matt Botvinick: Neuroscience, Psychology, and AI at DeepMind](https://lexfridman.com/matt-botvinick/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=3t06ajvBtl0)

<a id="s299"></a>

### 机器学习如何进入疾病治疗与在线教育？

Koller 谈机器学习治疗疾病、Insitro 的疾病模型和 Coursera 教育，也讨论 AI 不确定性及安全。

Daphne Koller / Lex Fridman Podcast · 2020-05-05 · [#93 – Daphne Koller: Biomedicine and Machine Learning](https://lexfridman.com/daphne-koller/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=xlMTWfkQqbY)

相关材料 · [AI 会怎样影响就业、人际关系、教育和生物研究？](work.md#s248) · [AI 药物发现能缩短哪些实验迭代，为什么仍需进入真实实验验证？](science.md#s358) · [深度学习如何用于癌症早诊、预防和治疗？](science.md#s326)

<a id="s312"></a>

### 人类决策与 AI 的可解释性怎样比较？

Kahneman 谈深度学习、自动驾驶难度、AI 与人的可解释性，以及用实验研究人类行为和协作。

Daniel Kahneman / Lex Fridman Podcast · 2020-01-14 · [Daniel Kahneman: Thinking Fast and Slow, Deep Learning, and AI](https://lexfridman.com/daniel-kahneman/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=UwwBG-MbniY)

<a id="s323"></a>

### 问答机器与人的对话、医疗判断差异在哪里？

Ferrucci 回顾 Watson 赢得 Jeopardy 后与人类的思路差异，讨论问答与对话、医疗诊断的可解释性、具身 AI 和 AI 风险。

David Ferrucci / Lex Fridman Podcast · 2019-10-11 · [David Ferrucci: IBM Watson, Jeopardy & Deep Conversations with AI](https://lexfridman.com/david-ferrucci/) · 官方节目简介与章节

[官方视频](https://www.youtube.com/watch?v=Whtt2H5_isM)

相关材料 · [ChatGPT 如何与计算工具结合，教育会受到什么影响？](learning.md#s247) · [AI 能补医生缺口，还是需要先限制诊疗权限？](business.md#s380)

<a id="s326"></a>

### 深度学习如何用于癌症早诊、预防和治疗？

Barzilay 的研究把深度学习用于化学与肿瘤学，覆盖癌症早期诊断、预防和治疗；简介也提到她在 MIT 教授 AI 课程。

Regina Barzilay / Lex Fridman Podcast · 2019-09-23 · [Regina Barzilay: Deep Learning for Cancer Diagnosis and Treatment](https://lexfridman.com/regina-barzilay/) · 官方节目简介

[官方视频](https://www.youtube.com/watch?v=x0-zGdlpTeg)

相关材料 · [AI 药物发现能缩短哪些实验迭代，为什么仍需进入真实实验验证？](science.md#s358) · [机器学习如何进入疾病治疗与在线教育？](science.md#s299)

---

[谁定方向，谁负责协调](agency.md) · [省下的时间和消失的入口](work.md) · [回到地图](README.md)
