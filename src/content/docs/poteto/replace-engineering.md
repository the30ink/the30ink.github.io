---
title: "Agent 会取代软件工程吗？"
description: "Grok Bot 发布第二天的对谈，和 Roshan Sadanani 一起。她说自己现在更像主厨：招 Bot、带 Bot，第二天早上来看它们交上来的活。"
date: 2026-08-13
cover: ../../../assets/poteto/replace-engineering.jpg
talk:
  no: 1
  kind: 访谈
  show: "MTS"
  original: "Are Agents About to Replace Software Engineering?"
  duration: "28:41"
  youtube: "A63sedG-p5Q"
  figures:
    - { value: "第 2 天", label: "Grok Bot 发布后的采访" }
    - { value: "2.81", label: "Grok 4.6 每个任务的平均花费（美元）" }
    - { value: "1 到 2 人", label: "做完几次大重构的人手" }
---

## 先回答标题

这场对谈发生在 Grok Bot 发布的第二天，也是 Grok 4.6 发布的当天，一起来的还有 Cursor 的 Roshan Sadanani。标题问 Agent 会不会取代软件工程，两人没有正面说会或不会，但意思很清楚：人还有很重要的位置，只是工程师每天做的事已经换了。

代码越来越多由 Agent 来写。人要做的变成三件：派活，验收，以及把代码库收拾到 Agent 也能写好的程度。这期只有不到半小时，又有现场演示，适合当作整个系列的入门。

## 一只叫 Benny 的小狗

故事从一个偷懒的念头开始。Cursor 每天收到大量 bug 报告，Lauren 说自己挺懒，想让 Agent 在她睡觉时把它们都修掉。于是她做了一个 Slack 机器人，头像是只小狗，名叫 Benny。[11:43](https://www.youtube.com/watch?v=A63sedG-p5Q&t=703s)

同事们纷纷来问：怎么做的，我能不能也做一个？公司里各个团队其实都在拼自己的机器人，有给工程用的，也有给运营用的，每一个都要花不少力气搭。Grok Bot 就是把这些整理成一个人人能用的产品：给它一个**身份**，一台**自己的电脑**，再加上**定时和自动执行的任务**。

现在只要有人对 Grok Bot 提意见，她的 Bot 就会自己去修，她来看代码。Grok Bot 的很大一部分，也是用 Grok Bot 做出来的。[12:42](https://www.youtube.com/watch?v=A63sedG-p5Q&t=762s)

## 像和同事说话，而不是操作软件

为什么界面长得像 iMessage？Roshan 说设计要求只有一条：保持简单。很多 AI 应用给了你很多控制权，也一起给了你复杂。[9:11](https://www.youtube.com/watch?v=A63sedG-p5Q&t=551s)

Lauren 的说法是，Cursor 是给重度开发者用的，到处是旋钮。这一次她们想换个角度：如果 Agent 更像同事，界面该是什么样？你不会盯着同事问“你现在在调用哪个工具”，你会直接和他说话，需要时看一眼他的屏幕。她听说有人把它分享给了自己的妈妈，妈妈也用起来了。[9:40](https://www.youtube.com/watch?v=A63sedG-p5Q&t=580s)

现场的演示也是这个思路。Roshan 让一个营销 Bot 去领英发帖，说自己正在上节目。画面上能看到它在自己的电脑里打开 Chrome，登录着 Roshan 的账号，写好内容并找到了要提到的账号。[4:16](https://www.youtube.com/watch?v=A63sedG-p5Q&t=256s)

## 她的一条生产线

轮到 Lauren 演示，能看到她怎么安排这支小队：[14:04](https://www.youtube.com/watch?v=A63sedG-p5Q&t=844s)

1. **幕僚长**先去翻当天的反馈，挑出值得处理的 bug。
2. 她说一声“派下去”，幕僚长就把任务分给一组 Bot，每个负责产品的一块功能。
3. 这些 Bot 再启动 Cursor 的云端 Agent，每个 Agent 都有自己的电脑，在里面改代码、跑应用。
4. 最后交到她手上的是 PR、录屏和截图。

这些 Bot 的头像都是猫。她说只是因为喜欢猫，想让它们有点个性。

整条线上，人只在两头出现：开头决定做什么，结尾判断做得行不行。[15:21](https://www.youtube.com/watch?v=A63sedG-p5Q&t=921s)

## 工程师的新工作

主持人问，团队和你刚来时比有什么变化。她的回答是，工程师像 Agent 的经理，但还有一项更重要的责任：让代码库保持在一种状态，连产品经理和设计师也能提交高质量的代码。[17:44](https://www.youtube.com/watch?v=A63sedG-p5Q&t=1064s)

做法有两样。

- **舍得重构，甚至重写。** 目标是让不那么聪明的 Agent，在这个代码库里也能把活干好。
- **把规矩写成硬约束。** 风格指南不要只放在文档里，要写成 lint 规则，违反了就过不了自动检查。

这样一来，质量不用指望 Agent 每次都记得，它绕不过去。这个想法后来成了她所有演讲的核心，到[第 08 期](/poteto/all-code-is-slop/)讲得最完整。

她自己也因此能做以前做不了的事。在 Cursor 的几次大重构和迁移，她基本是一个人，或者再加一位同事，带着 Agent 完成的。按以前的做法，一个团队要花几个月甚至几年。[18:36](https://www.youtube.com/watch?v=A63sedG-p5Q&t=1116s)

## 主厨的比喻

> I kind of think of my agents as sort of like a kitchen, a Michelin kitchen.
>
> 我有点把自己的 Agent 看成一间厨房，一间米其林厨房。

她喜欢吃，也喜欢拿厨房打比方。现在的她不再亲手做每一道菜，手下是一队雇来的厨师，用技能和重构教会它们照她的方式做菜。她负责最后摆盘，也负责把关。如果团队里每个工程师背后都有这样一队人，能解决的问题就多得多。她还补了一句：能做出来的功能，不是每个都该做。[20:47](https://www.youtube.com/watch?v=A63sedG-p5Q&t=1247s)

Roshan 从另一头说了同一件事：脑子里的点子永远比做得出来的多，他想要的是把“从想法到东西”的时间一压再压。[16:39](https://www.youtube.com/watch?v=A63sedG-p5Q&t=999s)

## 便宜本身就是能力

后半段聊到新模型。主持人念了 Cursor 自家评测的成绩：[23:40](https://www.youtube.com/watch?v=A63sedG-p5Q&t=1420s)

| 模型 | 得分 | 每个任务的平均花费 |
| --- | --- | --- |
| Grok 4.6（extra high） | 70.8% | 2.81 美元 |
| Fable 5 Max | 70.5% | 17.32 美元 |

Lauren 先承认自己不是典型用户：她在 Cursor 上班，token 不限量，可以随便用。但客户在意成本，所以她最看重的是“效果相当，价格低得多”。Roshan 说得更直白：如果每个月只有 20 美元预算，单个任务便宜了，你就能多做几件事，多养几个 Bot。[24:32](https://www.youtube.com/watch?v=A63sedG-p5Q&t=1472s)

## 还没做的

她提到自己早期试着给 Grok Bot 接过 iMessage，可以直接发短信给 Bot，当时还没定要不要正式做。理由还是那一句：如果它是同事，你就该能在 Slack 以外的地方找到它，给它发短信，给它打电话。[22:49](https://www.youtube.com/watch?v=A63sedG-p5Q&t=1369s)

三个月后，在[第 09 期](/poteto/live-qa/)里，打电话已经是现成的功能。

## 从哪里开始

如果你也想有一个 Benny，不用从全自动开始。可以先只让它做分拣。这段提示词是按这期的思路写的，不是她的原话。

```text
每天早上看一遍昨天新来的反馈和 bug 报告。
合并重复的，挑出最值得修的三条，说明理由和复现步骤。
先不要改代码，等我说“派下去”再动手。
```

## 听的时候留个心眼

- 这是新品刚发布时的宣传采访，两位嘉宾都是产品方。演示都成功了，但没有讲失败率。
- 跑分来自 Cursor 自己的评测，参加比较的又有自家的模型，看个大概就好。
- 当时是 8 月，“我来看代码”还是她的日常。三个月后她已经大多不看代码，只看证据。可以对着[第 08 期](/poteto/all-code-is-slop/)看这个变化。

*依据这期的完整逐字稿写成。正文里的时间可以点，会从那一段开始播放。*
