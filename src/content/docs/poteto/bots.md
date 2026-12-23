---
title: "为什么 Agent 正在变成 Bot"
description: "一个月 11,000 个 PR 里，新功能不到两成。代码已经写得够好，难的是说清楚想要什么，所以她最常用的技能，是让 AI 先用一句话复述任务。"
date: 2026-12-04
cover: ../../../assets/poteto/bots.jpg
talk:
  no: 10
  kind: 播客
  show: "Latent Space"
  original: "Why AI Agents Are Turning Into Bots"
  duration: "1:02:38"
  youtube: "wyM8cSv85hk"
  subtitles: true
  bilibili: { id: BV1MPkbzHEbJ, label: 双语字幕 }
  figures:
    - { value: "11,000", label: "团队上个月合并的 PR" }
    - { value: "不到 20%", label: "其中用来做新功能的比例" }
    - { value: "10 到 15 个", label: "Lauren 自己在用的 Bot" }
---

## 从工具到同事

这期录在 Grok Bot 1.0 发布当天，嘉宾是 Lauren 和做视频、讲产品的同事 Matt Palmer。主持人抛出的问题是：大家为什么开始把 Agent 叫作 Bot？表面看只是换了个更短的词，但他觉得背后的东西变了：Bot 更像一个数字同事，会一直学习，会参加你的会，也会主动来找你。[2:31](https://www.youtube.com/watch?v=wyM8cSv85hk&t=151s)

两位嘉宾讲了一个小时，可以归成三件事：怎么把 Bot 用起来，为什么现在最难的是说清楚自己要什么，以及现在的模型还差在哪里。

## 用 Bot 的四个台阶

Matt 把用法分成三级，Lauren 又补了第四级。[8:26](https://www.youtube.com/watch?v=wyM8cSv85hk&t=506s)

1. **先接上，再提问。** 连上邮箱、Notion、Slack 之类的三样东西，然后问那些你本来要自己翻的问题。Matt 那天早上想找去年买的一双 Nike，型号、尺码、在哪买的都忘了，在 Gmail 里搜不到，Bot 找到了。
2. **当成招人。** 回头看自己每天在做的事，问一句：如果要雇人来做，能不能让 Bot 来做？
3. **组一支小队。** 一个 Bot 在 X 上收集反馈，收到后交给另一个，由它去启动云端的编程 Agent。
4. **从头做到尾。** 从想法、写代码、上线，到监控和修 bug，全程不用人接手。Lauren 把它看作终点，也说自己不太喜欢“软件工厂”这个叫法。[10:30](https://www.youtube.com/watch?v=wyM8cSv85hk&t=630s)

她给自己的秘诀只有一条：多接东西。日历、表格、银行账户、X 都连上，Bot 才能自己去拿上下文，不用你来回复制粘贴。她现在更常在 Slack 里和 Bot 说话，因为同事也能加进来，几个人和一个 Bot 在同一条讨论里把功能做出来。[7:01](https://www.youtube.com/watch?v=wyM8cSv85hk&t=421s)

1.0 里她最看重的也是主动性。录节目这天她人在大会现场，Bot 替她去开会。它知道她正在做性能优化，会上有人提到相关的点子，它就会记下来，带回来给她。[12:37](https://www.youtube.com/watch?v=wyM8cSv85hk&t=757s)

## 一万多个 PR，不等于一万多个功能

团队上个月合并了 11,000 个 PR。她特意解释，拿去做新功能的不到两成，其余都在打磨：修 bug，让应用更稳、更快。[15:41](https://www.youtube.com/watch?v=wyM8cSv85hk&t=941s)

团队还会不断地把功能撤下来。平时谁有想法，就自己做出来，藏在开关后面，再打开给全公司试，听大家说喜欢还是讨厌。内部没人爱用的，就不发布。她认为这种对产品方向的判断，目前还没法交给 Agent。[49:04](https://www.youtube.com/watch?v=wyM8cSv85hk&t=2944s)

## 难的是说清楚你要什么

她最近最喜欢的一个技能叫 In Your Own Words，只有一句话：让 Agent 用自己的话，把你刚才说的复述一遍。

> The bottleneck has really become intent. Does the agent actually understand what you said, and is it building the right thing?
>
> 瓶颈其实已经变成了意图：Agent 真的听懂你说的了吗？它做的是对的东西吗？

代码默认就能写得不错，方向错了才最浪费。这个技能还有第二个用处：帮你补上不会说的词。她做游戏时想配乐，自己完全不懂音乐，就让 Agent 先复述、再给几段短样，确认是她想要的才往下做。[17:03](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1023s)

Matt 接着说，这也是“还要不要学编程”的答案。想让动画先快后慢，不知道“缓动曲线”这个词，就只能比划半天。你得会说那个行当的话，而这些话，正好可以在和 Agent 来回沟通时学会。[18:28](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1108s)

## 技能写得越少越好

pstack 是她开源的一套技能，但她在这期里反复讲的是怎么删。

**别让技能自己跳出来。** 每个技能的名字和简介都会占上下文，装多了会互相干扰，甚至被截断。主持人的经验是最多 100 个。pstack 里的技能都设了 `disable-model-invocation`，只有你点名时才加载。[22:44](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1364s)

**别把技能写成事故清单。** 每踩一个坑就往里加一条，最后只剩一长串 bug。她把这叫过拟合。可以从具体的事故写起，但要往上提炼成一条原则，比如“先质疑前提”：一个问题怎么也解不开时，回头检查当初的假设是不是错了。[28:49](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1729s)

**常用的才值得考核。** 如果只是保存一段常说的话，没必要测。要是每次都会用到，就先定评分标准，再让模型打分。裁判最好换一家的模型，因为她发现模型会偏爱自家的回答。[26:24](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1584s)

她预计 pstack 会越缩越小，先只剩原则，最后连原则也不需要。一两年后它可能就消失了，因为模型自己会了。[30:11](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1811s)

## 现在还差在哪

主持人说，自己连让两个 Bot 好好对话都费劲。Lauren 承认这确实难：模型不太懂“身份”。群里谁在说话、谁说了算、该多听谁的，人一眼就能看出来，它看不出来。所以现在还得靠模型外面那层程序来教。[33:15](https://www.youtube.com/watch?v=wyM8cSv85hk&t=1995s)

Bot 之间的协作已经在用了。她会对自己的 Bot 说，去和同事 Ian 的 Bot 聊清楚，带一个 PR 回来。她的评价是“还行”，离真正的同事还有距离，也许要再过半年到一年。[33:56](https://www.youtube.com/watch?v=wyM8cSv85hk&t=2036s)

团队内部也有分歧，最早的一个是：该多做按钮和界面，还是交给模型自己发挥？结果是界面一直很克制，和刚发布时相比，没有多出多少东西。[46:18](https://www.youtube.com/watch?v=wyM8cSv85hk&t=2778s)

## 别忘了还没跟上的人

最让她意外的不是工程师怎么用，而是销售、财务同事第一次用上时眼睛发亮的样子。她说那像他们的 iPhone 时刻。把每天做的事翻译成自动化，本来就是一门手艺，而聊天的方式让这件事变得自然。[36:01](https://www.youtube.com/watch?v=wyM8cSv85hk&t=2161s)

她年初还处在倦怠里，现在觉得自己在做最好的工作。她希望别人也能这样，所以讲 AI 时尽量讲得实在，不渲染成什么都能解决的魔法。[52:38](https://www.youtube.com/watch?v=wyM8cSv85hk&t=3158s)

与此相对的是她说的“效率表演”：一直在搭自己的工厂，什么事会触发什么事，设计得很漂亮，可一问 token 花到哪里去了，答不上来。判断的办法很简单：你原本要做成的那件事，做成了吗？[55:47](https://www.youtube.com/watch?v=wyM8cSv85hk&t=3347s)

## 从哪里开始

下次交代一件稍大的事之前，先让 AI 复述一遍。这段提示词是按这期的思路写的，不是她的原文。

```text
先别动手。用你自己的话说一遍：我想要什么，做成是什么样子，哪些不在范围里。
再列出你替我做的假设，以及我可能没想到的问题。
我确认之后你再开始。
```

## 听的时候留个心眼

- 两位嘉宾都是做这个产品的人，又赶上 1.0 发布当天，介绍功能的部分可以当作产品介绍来听。
- 11,000 个 PR 和“不到两成”都是她的口头说法。[第 08 期](/poteto/all-code-is-slop/)的幻灯片给的数是 10,926。
- “最多 100 个技能”是主持人的经验，不是测出来的上限。

*依据 [Latent Space](https://www.youtube.com/watch?v=wyM8cSv85hk) 这期的完整字幕写成。正文里的时间可以点，会从那一段开始播放。*
