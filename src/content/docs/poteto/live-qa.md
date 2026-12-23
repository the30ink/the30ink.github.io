---
title: "Grok Bot 现场答疑"
description: "从开会记笔记、打电话聊到怎么省额度。最实用的一条：做法稳定下来就写成技能存进 Git，别一直占着上下文；也别让它每五分钟醒一次。"
date: 2026-11-20
cover: ../../../assets/poteto/live-qa.jpg
talk:
  no: 9
  kind: 直播
  show: "Matt Palmer"
  original: "Grok Bot Q&A with Lauren Tan"
  duration: "1:26:32"
  youtube: "doLKqG8TefU"
  figures:
    - { value: "约 12 个", label: "她现在用的 Bot" }
    - { value: "7%", label: "同一套餐多出来的用量" }
    - { value: "15%", label: "定时任务最多能多跑的次数" }
---

## 一场什么都能问的直播

Grok Bot 1.0 上线那周，Lauren 和同事 Matt Palmer 开直播回答观众提问，将近一个半小时。问题很散，从开会、打电话问到怎么省额度，又有不少观众讲自己的用法。

这篇按主题重新整理：先说新功能，再说额度，然后是最值得记住的一条工程经验，最后是两人都不肯交给 Bot 的事。

## 它现在能做什么

**开会。** Bot 可以进 Google Meet 和 Zoom 做笔记。真正有用的是，在会议聊天里 @ 它，它会当场去查 Notion、翻 Slack，再把结果回给大家。[0:39](https://www.youtube.com/watch?v=doLKqG8TefU&t=39s)

**打电话。** 它有自己的邮箱地址，也能替你打电话，比如改约牙医、排保险公司的队，遇到“按 1 转人工”也能应付。你能看着实时文字，随时把电话接过来。直播里说，当时还打不了国际电话。[7:38](https://www.youtube.com/watch?v=doLKqG8TefU&t=458s)

**分享给别人。** 把自己的 Bot 做成模板，会生成一份不含私人数据的公开副本，对方一键就能装上。[6:10](https://www.youtube.com/watch?v=doLKqG8TefU&t=370s)

**连上家里的机器。** 接入 Tailscale 以后，Bot 可以调用你家里电脑上的工具。有观众让它每晚排好孩子的睡前播放列表，也有人拿它查家里的网络问题。[10:31](https://www.youtube.com/watch?v=doLKqG8TefU&t=631s)

## 额度都花到哪里去了

先看账单：在设置的用量页面里，能看到每个 Bot 各用了多少。她给的第一条省钱建议很朴素，合并或者删掉一些定时任务。[3:54](https://www.youtube.com/watch?v=doLKqG8TefU&t=234s)

为什么是定时任务？它像闹钟，到点就把 Bot 叫醒，不管有没有新情况，醒一次就花一次钱。Matt 常见到的情形是，用户养着 6 个 Bot，却挂了十五到二十个定时任务。

更好的办法是 **webhook**，也就是由外面的事件来叫醒它：有新工单了，有人留言了，才起来干活。她觉得这是被低估的功能，也在等一项新的 MCP 规范，让更多工具都能这样通知 Bot，不用每小时去翻一遍日历。[4:36](https://www.youtube.com/watch?v=doLKqG8TefU&t=276s)

| 费额度的地方 | 怎么改 |
| --- | --- |
| 定时任务太多 | 合并，或者改成有事才叫醒 |
| 一个任务里塞太多活 | 精简，只留真正要每天看的 |
| 把大文档、大表格整份贴进对话 | 让它去文件里查需要的那一段 |

团队自己也在优化。那一周同事公布的数字是，同样的套餐能多用 7%，定时任务最多能多跑 15%。[13:24](https://www.youtube.com/watch?v=doLKqG8TefU&t=804s)

## 用久了会跑偏，怎么办

这是整场最值得记住的一段。有人问，和一个 Bot 聊得久了，它会慢慢忘记之前的约定，怎么办？

她的回答是，别指望对话记录。等一件事的做法稳定下来，就让 Bot 把它写成一个技能，再存进 Git 仓库里管理版本。[17:49](https://www.youtube.com/watch?v=doLKqG8TefU&t=1069s)

> You've basically moved that out of the context window into its own truth.
>
> 等于是把它从上下文里搬了出来，让它自己成为一份依据。

道理是，对话会越来越长，早先说过的话会被压缩、被冲淡。技能是一份单独的文件，每次都从头读，改了什么也查得到。

## 到底要几个 Bot

两人都走过一条弯路：先是一个也没有，然后兴奋地建了一大堆，管不过来，最后又收回到几个。Lauren 现在大约有 12 个，但她说你不需要这么多，一个主力 Bot 就能做很多事。[9:31](https://www.youtube.com/watch?v=doLKqG8TefU&t=571s)

判断要不要新建一个，看这个问题是不是**反复出现**。只做一次的事，做完就扔。写代码这类重活交给云端的编程 Agent，它有自己的电脑，做完就消失，也不会把 Bot 的上下文弄乱。[19:47](https://www.youtube.com/watch?v=doLKqG8TefU&t=1187s) [23:13](https://www.youtube.com/watch?v=doLKqG8TefU&t=1393s)

还可以指定一个主 Bot，像幕僚长一样，不知道该找谁时就找它。[22:19](https://www.youtube.com/watch?v=doLKqG8TefU&t=1339s)

## 两种最常见的用错

**只拿它聊天。** 她觉得最大的问题是想得太小。Bot 有自己的电脑，会用浏览器，还能主动做事，只拿来问答，这些就全浪费了。聊天机器人是大模型最早的样子，同事才会替你把事做完。[31:23](https://www.youtube.com/watch?v=doLKqG8TefU&t=1883s) [36:01](https://www.youtube.com/watch?v=doLKqG8TefU&t=2161s)

**让它每五分钟醒一次。** 先想清楚这个任务到底在查什么，多久查一次才有意义。[33:20](https://www.youtube.com/watch?v=doLKqG8TefU&t=2000s)

## 不交给 Bot 的事

聊到写作，两人的态度很一致。

Matt 的底线是，不把沟通外包给 AI。直接把 Bot 写的东西发出去，就是垃圾进、垃圾出。[33:45](https://www.youtube.com/watch?v=doLKqG8TefU&t=2025s)

Lauren 也不用 Bot 写作。她说写作对她来说就是一种思考。用语音和 AI 聊，容易变成一连串快问快答；打字会逼着脑子想清楚自己到底要说什么。[34:14](https://www.youtube.com/watch?v=doLKqG8TefU&t=2054s)

另一条界线是隐私。能放进密码管理器的东西，可以放进 Bot 的保险库，它用得上，但看不到密码本身。千万别把密码和密钥直接贴进聊天框。[1:04:20](https://www.youtube.com/watch?v=doLKqG8TefU&t=3860s)

## 观众都拿它做什么

这一段适合找灵感。以下都是直播里讲到的用法，效果是当事人自己说的。[47:07](https://www.youtube.com/watch?v=doLKqG8TefU&t=2827s)

- 咖啡店老板用它看收银数据，决定哪些该下架，再排员工的班。
- 有人让它核对医院账单和保险公司的报销说明。
- 有人把展会上收到的名片交给它整理。
- 有人用它定期找奖学金，也有人用它挑婚礼摄影师。

它们的共同点是：资料散在好几个地方，规则不复杂，但人做起来很烦。

## 从哪里开始

挑一件你已经和 AI 说过好几遍的事，把它固定下来。这段提示词是按这期的思路写的，不是她的原话。

```text
回顾我们最近做这件事的几次对话，把已经稳定的做法写成一个技能。
只写步骤、判断标准和我纠正过的地方，不要写某一次的具体内容。
存进我的仓库，以后每次先读它再动手。
另外，检查你现在的定时任务，哪些可以合并，哪些可以改成有事才触发。
```

## 听的时候留个心眼

- 两人都在做这个产品，这场更像官方答疑，不是第三方评测。
- 7% 和 15% 是同事公布的数字，正式文档里没有找到对应说明。
- 功能更新很快，电话、短信和额度规则以现在的官方文档为准。

*这期没有找到公开的完整逐字稿，依据 [poteto.fyi](https://poteto.fyi) 和 [lushinshang 的导读](https://lushinshang.github.io/grok-bot-qa-lauren-tan/) 两份第三方整理互相核对写成。正文里的时间可以点，可能有几秒出入。*
