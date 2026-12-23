---
title: "我们每天在用的 14 个 Bot"
description: "设计负责人 Peng Zheng 和她各自亮出自己的 Bot：有的买耗材，有的卖二手麦克风，还有一个 Dr. Eggbot 专门设计和检查别的 Bot。"
date: 2026-09-27
cover: ../../../assets/poteto/14-bots.jpg
talk:
  no: 5
  kind: 访谈
  show: "Peter Yang"
  original: "We Built Grok Bot. Here Are Our 14 Best Bots"
  duration: "45:04"
  youtube: "xZ5TEaleUdg"
  bilibili: { id: BV1LjHR6iE1K, label: 中文配音 }
  figures:
    - { value: "5 美元", label: "二手麦克风没人买时，每周自动降价" }
    - { value: "30 分钟", label: "Bot 巡看一次 X 上的提及" }
    - { value: "前 5%", label: "Peng 亲手做的设计部分" }
---

## 两个造 Bot 的人，各自怎么用

这期是整个系列里最具体的一期。主持人 Peter Yang 请来 Grok Bot 的设计负责人 Peng Zheng 和 Lauren，让两人打开自己的 Bot，一个个演示。

Peng 的 Bot 管生活和设计，Lauren 的管工程。看完会发现，花样虽多，路数是同一条：先看着它做，再纠正，然后写成技能，最后才放手。

## Peng 的 Bot：把一整件事交出去

**幕僚长。** 不知道该找谁，就丢给它。买 3D 打印耗材时，它不只下单，还顺手把颜色和数量记进 Notion 的库存表。[1:23](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=83s)

**卖二手麦克风。** 一张照片加一句话，它就去查官网现价，比较本地同类的最低价，写好描述发布。没人买，每周自动降 5 美元。写描述时，它需要知道 Peng 平时的语气，就自己去问负责写作的那个 Bot，不用人再贴一遍。[2:26](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=146s)

**设计师。** 连着 Figma，还有一份技能写着 Peng 的配色、字体和间距。Peng 现在的分工是自己做前 5%，画出一个关键画面，剩下的让 Bot 铺满整个流程。

**做播客。** 给一篇文章的链接，它变成一段音频。

还有一个纯粹为了好玩的项目。Peng 给旧金山唐人街的果蔬店拍了张照片，做成黏土模型似的小场景，后来干脆发展成一个打卡网站：发一张照片，Bot 生成白天和夜晚两个版本，去掉背景，发到网站上。Peng 说，自己已经不需要网站后台了，Bot 就是后台。[10:07](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=607s)

## 让几个 Bot 在群里吵一架

遇到需要多种眼光的事，Peng 会把产品、设计、工程三个 Bot 拉进同一个群，丢进去一个点子让它们讨论。演示用的点子是，做一个把猫叫翻译成英文的应用。[6:41](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=401s)

@ 了谁，就只有谁回答；谁都没 @，它们自己决定要不要插话。Peng 说，难的是让它们共享一场对话，同时各自的记忆又不串。

这背后是 Peng 对 Bot 的理解：对话用完就丢，**Bot 是一个长期存在的角色**，有名字、有记忆、有工具。能重复用的东西，都放进角色里；每个项目另开一段对话。[8:01](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=481s)

## Lauren 的 Bot：一条流水线

她的 Bot 主要用来做工程，大多有名字：

| 名字 | 做什么 |
| --- | --- |
| Potato | 大约每 30 分钟看一次 X 上的提及，把重复的反馈合成一条 |
| Matcha | 工程组长，只拆活、派活、盯进度 |
| 工程 Bot | 接到任务后启动云端 Agent，再检查交回来的 PR |
| Dr. Eggbot | 设计和检查别的 Bot |
| Crumb | 清理电脑里占地方的文件 |
| Suki | 私人助理，管吃饭、购物和出行 |

最值得学的是 Matcha 的一条规定。她在说明里写死了：**永远不要自己动手**，一律交给手下。组长一旦亲自干活，就没人盯全局了。手下的工程 Bot 也不干重活，它们启动云端 Agent，按任务难度挑模型。于是从 Potato 发现问题，到 PR 做好，她不用复制粘贴任何东西。[25:39](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=1539s)

有些 PR 会自动合并。她承认，有时等代码已经上去了，自己才看一眼，说一句“嗯，看着不错”。

## 专门造 Bot 的 Bot

Dr. Eggbot 有两个用处。一是按她要求的严谨程度，帮她设计新的 Bot。二是定期体检：翻看所有 Bot 的聊天记录，指出哪个总在同一个地方出错，建议加个技能、换个 Bot，或者改一改定时任务。[18:09](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=1089s)

它还会挑出太勤快的任务。每 10 分钟醒一次，一天就是一百多次，额度很快见底。

## Suki 订票，但先问一声

Suki 有自己的电话号码，会发短信提醒她吃饭，学会了用外卖软件点餐，也会补货。[21:27](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=1287s)

最复杂的一次是订行程：从加州橙县出发，经丹佛、伦敦、阿姆斯特丹再回家。Suki 从 Slack 里的一个链接开始，列出几种方案，**等她点头才下单**。她挑剔的地方也很具体，不要红眼航班，不要最后一排。

花钱、发消息、对外承诺这类事，在她这里仍然要先问人。

## 信任是一级一级来的

聊到最后，主持人问，怎么才敢放手？

> I think it ultimately comes back to trust, right?
>
> 我觉得，说到底还是信任的问题，对吧？

她的办法不是壮胆，而是走四步：[38:59](https://www.youtube.com/watch?v=xZ5TEaleUdg&t=2339s)

1. **看着它做**，花时间坐在旁边。
2. **当场纠正**，直到一整遍都顺。
3. **写成技能**，比如输入 `/expense-report`，第一次就能做对。
4. **再设成自动**，比如收到带收据的邮件，就自动报销。

跳过前两步直接到第四步，出错时你连它错在哪都不知道。

## 从哪里开始

先造一个会挑毛病的 Bot，比多造几个干活的更值。这段提示词是按这期的思路写的，不是她给 Dr. Eggbot 的原文。

```text
每周检查一次我所有的 Bot 和它们最近的对话。
找出反复出错的地方，建议是加技能、改说明，还是合并掉某个 Bot。
列出太频繁或者没产出的定时任务。
只提建议，不要直接修改，等我确认。
```

## 听的时候留个心眼

- 标题说 14 个，节目里没有给出一份编号清单，上面只列了讲得清楚的。
- 嘉宾是产品的设计和工程负责人，演示的多是顺利的情况。
- 有的第三方整理说 Suki 是“自主”订的票。对照字幕，它是先提方案、得到同意才下单的。

*依据这期的完整自动字幕写成，时间参考 [Creator Economy 的章节表](https://creatoreconomy.so/p/grok-bot-team-14-best-bots-peng-zheng-lauren-tan) 和 [poteto.fyi](https://poteto.fyi)。正文里的时间可以点，会从那一段附近开始播放。*
