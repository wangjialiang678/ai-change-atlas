# 九座同名的城堡

给七岁的孩子想一件玩具，手边有一个纸袋、一块施工剩下的砖头和一台闲置的风扇。只能交一个最终方案。

有九份回答把玩具叫作 *Build-a-Breeze Castle*，姑且译成「搭一座微风城堡」。[沃顿 Mack Institute 的报道](<https://mackinstitute.wharton.upenn.edu/2025/new-in-nature-chatgpt-decreases-idea-diversity-in-brainstorming/>)把这写成九位参赛者想到了同一个名字。这个细节太好记了，值得翻回去看一眼。

**打开存放答案的三个文件，故事变了。** 不分大小写搜这个完整名称，每份最多记一次。纯人写的 [98 份](https://osf.io/yfku5/)里没有，人借助 ChatGPT 写的 [102 份](https://osf.io/xa98z/)里也没有。九份都在[研究者直接收集的 100 份模型回答](https://osf.io/5e2x3/)里，六处是小写 a，三处是大写 A。九份正文并不完全相同。

[原实验附录第 7–8 页](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41562-024-01953-1/MediaObjects/41562_2024_1953_MOESM1_ESM.pdf#page=7>)的注释写了这组如何产生。研究者把同样的问题交给 ChatGPT，直接保存回答。九次同名能描述这个模型在这道题上的倾向。它无法告诉我们九个人看过 AI 后会不会交出同一个点子。

## 同一道题，为什么两组研究者会讲出不同的故事？

[Byung Cheol Lee 与 Jaeyeon Chung，2024-08-12](<https://www.nature.com/articles/s41562-024-01953-1>)关心个人。人机组自报平均考虑了 2.45 个点子，纯人组 1.68 个。最终每人各交一份，创意综合评分平均 4.84 对 3.66，满分 7 分。回查实验 2B 的[附录 H](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41562-024-01953-1/MediaObjects/41562_2024_1953_MOESM1_ESM.pdf#page=27>)和[附表 1](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41562-024-01953-1/MediaObjects/41562_2024_1953_MOESM1_ESM.pdf#page=35>)，看原语 *ideas considered* 和 *creativity score*。自报想过几个、交了几份和评委怎么打分是三件事。

[Lennart Meincke、Gideon Nave 与 Christian Terwiesch，2025-05-14](<https://www.nature.com/articles/s41562-025-02173-x>)把同一批答案铺在一起。即便人机组没撞上那座城堡的名字，按文件顺序，102 份里也只有 42 份与前面每份都没达到相似阈值。纯人组是 98/98，模型直接答是 6/100。[再分析附表第 4–5 页](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41562-025-02173-x/MediaObjects/41562_2025_2173_MOESM1_ESM.pdf#page=4>)采用英文文本向量，阈值 0.80。换成 0.85，人机组会变成 73 份。名字和内容是两种比较，文字相似和能不能走不同的商业路线又是两件事。

[原作者回应](<https://www.nature.com/articles/s41562-025-02195-5>)也区分了个人和集合。这里有一场争论、一篇报道，底下仍是同一批 300 份回答。

**回查办法**　[原研究](https://osf.io/rzn87/) · [再分析](https://osf.io/zf3s2/) · [三个文件的版本记录](<https://api.osf.io/v2/nodes/zf3s2/files/osfstorage/67507aa667c4521b29e751ac/>)。同名计数是本笔记 2026-12-20 复查。分组、均值和判重数另用正式附表及公开数据核对。未收录答卷。题目只用于研究创意。

[如果想知道十人开会会怎样](../threads/ideas.md) · [另一批人写的故事](stories.md) · [地图](../README.md)
