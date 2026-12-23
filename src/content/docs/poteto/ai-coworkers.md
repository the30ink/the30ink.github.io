---
title: "AI 同事的崛起"
description: "Grok Bot 从第一行代码到上线只用了七周。有个功能是在一条 200 条消息的 Slack 讨论里做完的，她没打开过 Cursor，只看录屏和截图。"
date: 2026-11-14
cover: ../../../assets/poteto/ai-coworkers.jpg
talk:
  no: 7
  kind: 播客
  show: "Y Combinator · The Lightcone"
  original: "The Rise Of AI Coworkers"
  duration: "1:00:06"
  youtube: "y1-9yeYLJUo"
  bilibili: { id: BV1uGsY66EHh, label: 中英字幕 }
  figures:
    - { value: "7 周", label: "从第一行代码到上线" }
    - { value: "200 条", label: "做完一个功能的 Slack 讨论" }
    - { value: "4,000", label: "Roman 说她每月提交的 PR" }
---

## 三条原则

这期请来了 Grok Bot 的两位核心成员，Lauren 和 Roman Ugarte，主持的是 YC 的 Garry Tan、Jared Friedman 和 Craig Cannon。

Grok Bot 原本是内部的小项目，从第一行代码到上线只用了七周。Roman 说，它的设计有三条原则：[0:28](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=28s) [1:09](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=69s)

1. **围着 Bot 组织工作**，不围着聊天记录，也不围着文件。每个 Bot 有名字、职责和技能。
2. **人用什么，它就用什么。** 所以它有自己的电脑，不只是接几个接口。
3. **一直在线，会主动来找你**，不用等你去戳它。

有意思的是内部的反应：最懂 AI 的人喜欢，最不碰 AI 的人也喜欢。

## 把活交出去，分三步

Roman 看到大家用 Bot 的过程很像带新人：先给一件小事，再给一个目标，最后给一整份工作。[3:44](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=224s)

市场团队已经走得很远。他们给 Bot 开了 Google 和 Facebook 的广告账号，配了预算，让它和设计团队的 Bot 一起测试哪张图效果好。客服团队的 Bot 会先复现用户的问题，再处理排队的工单。

换到权限上，也是三级台阶：[21:20](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1280s)

| 台阶 | 能做什么 | 例子 |
| --- | --- | --- |
| 第一级 | 只能看，不能动 | 在 Slack 里回答数据问题的 Bot |
| 第二级 | 能把一件事从头做完 | 像下面 Lauren 那次，做完一个功能 |
| 第三级 | 负责一整块工作，一直盯着结果 | Roman 说，离这里还相当远 |

## 一个 Bot 管一件事

要几个 Bot？Lauren 说看你自己的脑子怎么分类，可以每个客户一个，也可以每种职能一个。她自己有几个通用的，再加几个专门的。[6:49](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=409s)

Roman 更偏向专一。招人时，你想要的是一个每天醒来就琢磨同一个问题的人，不是什么都操心一点的人。所以每个 Bot 只管一件事，由最懂这件事的人来带，像带学徒。[9:00](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=540s)

## 一条 200 条消息的讨论，做完一个功能

主持人请 Lauren 讲讲，从 Slack 里的一句话到合并 PR，中间到底发生了什么。[22:56](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1376s)

她把 X 上看到的一段视频丢进 Slack，问 Bot：要支持这个功能，得做些什么？Bot 启动了一个 Cursor 云端 Agent，在它自己的电脑里跑起 Grok Bot，做出原型，把录屏和截图发回来。同事 Samantha 和一位产品经理也在同一条讨论里提意见，Bot 接着改。

> I didn't even look at Cursor for this project. We did it all in this Slack thread.
>
> 这个项目我连 Cursor 都没打开过，全是在这条 Slack 讨论里做完的。

来回大约 200 条消息，功能做完了。她没有读过那个 PR，只看 Bot 交上来的证据。[25:09](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1509s)

她把这叫**外循环**。以前她去 Slack 上和同事聊完，再把上下文复制给 Agent。现在 Bot 就待在事情发生的地方，这段搬运的活省掉了。[5:08](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=308s)

她马上补了一句：走到这一步花了很长时间。技能要对，代码库要有护栏，以前花在人工审查上的功夫，得先写进代码库和工具里。[26:00](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1560s)

## 公开干活，好办法才会传开

pstack 的灵感来自主持人 Garry Tan 的 gstack。她的比喻是厨师的刀：每个厨师都带着自己的一套刀进厨房。公司内部的代码库里也装着一份，名字改成了 Lauren mode，Bot 启动的云端 Agent 用的是同一套。她鼓励大家拿去改成自己的。[27:05](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1625s) [27:38](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1658s)

Roman 看重的是另一件事。写代码以前是一个人关起门来做，别人学不到。现在大家在公开的 Slack 频道里和 Agent 干活，有人看到同事从一条讨论里启动了 Agent，第二天就照着做。最会用的那 1% 的人，就这样带动了整个公司。[30:49](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=1849s)

## 最难的是人情世故

多个人和一个 Bot 一起工作，是还没解决的问题。Roman 说，它像一个刚入职、完全不会看气氛的员工，不知道该听谁的，不知道谁懂这件事，也不知道谁能拍板。[14:46](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=886s)

权限该怎么给？他们的办法是先问一句：**如果来的是个人，你会怎么做？** 给一台电脑，给一套账号，按岗位和资历限定范围，信任多了再放宽。不需要为 Bot 另外发明一套规矩。[16:21](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=981s)

Bot 之间也会聊天，而且人看得到。Lauren 让一个 Bot 当组长去管几个工程 Bot，她给组长提了意见，组长转头就把手下训了一顿。

## 不靠审查，靠地基

桌面版 Grok Bot 用的是 Electron。界面那条线程很怕重活，一忙就掉帧。她们没有指望审查代码时把问题挑出来，直接规定主进程和界面进程不能互相引用，由自动检查把关。规矩定好以后，就再也不用想这件事了。[49:18](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=2958s)

很多大量用 AI 写的应用，开头很快，后来越来越卡。她说 Grok Bot 没有走上这条路，质量和数量可以兼得。[49:46](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=2986s)

她还说到两样自己已经少用的东西：一是单独的“计划模式”，二是让几家模型轮流挑刺的审查技能。后者容易钻牛角尖，而且模型不懂产品上的取舍。与其加一层审查，不如把同样的力气花在代码库上。

如果只做一件事，她建议先教会 Agent 像用户那样把应用跑起来，并且能测出快慢。会自己检查，才能一直循环下去。

> The new job of a software engineer is to figure out how to get this to happen.
>
> 软件工程师的新工作，就是想办法让这件事能够发生。

## 什么该自动，什么不该

团队有一条叫 Sandy 的流水线，每天读几千条用户反馈。小 bug 由它复现、修好、合并，凌晨三点自动发布，不用人看。[53:46](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=3226s)

用户天天看到的核心界面就不走这条路。改动先在内部用，用到比舒服的时间还久一点。内部没人真心喜欢，就不发布；只有一半人喜欢，也不发布。[54:24](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=3264s)

Lauren 的自动化也只管维护：性能、bug、用着别扭的地方，不拿来做新功能。她认为判断力和品味不会过时，因为软件是做给人用的。[55:05](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=3305s)

Roman 说，写代码已经不是瓶颈，瓶颈变成了大家对方向有没有共识。人人都能把点子变成 PR，全部合进去，产品就会变成拼凑出来的怪物。[52:20](https://www.youtube.com/watch?v=y1-9yeYLJUo&t=3140s)

## 从哪里开始

挑一个你常去提问的地方，先放一个只读的 Bot，走稳第一级台阶。这段提示词是按这期的思路写的，不是他们的原话。

```text
你负责回答这个频道里关于【某件事】的问题。
现在只能查资料，不能修改任何东西，也不要替我对外发消息。
每次回答写清楚依据来自哪里。拿不准谁说了算的时候，先问我。
每周五列出你答错或被纠正的地方，我们再决定要不要放宽权限。
```

## 听的时候留个心眼

- 两位嘉宾是产品的核心成员，Garry Tan 自己也做同类工具，三方都看好这个方向。
- 4,000 个 PR 是 Roman 的说法。Lauren 在[第 08 期](/poteto/all-code-is-slop/)说自己上个月约 3,000 个，两期同一天放出，口径不同。
- 她说自己在一家 token 不限量的实验室工作，是替大家探路的人。照搬之前先算算自己的账。

*依据 [AI Tinkerers 的完整逐字稿](https://aitinkerers.org/explore/topics/episodes/17-the-rise-of-ai-coworkers/transcript) 写成，时间参考 [poteto.fyi](https://poteto.fyi)。正文里的时间可以点，没有标时间的段落，是逐字稿里没有对应的时间点。*
