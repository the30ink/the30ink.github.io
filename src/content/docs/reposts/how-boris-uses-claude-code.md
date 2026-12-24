---
title: 我现在这样用 Claude Code：12 条技巧
date: 2026-12-24
cover: ../../../assets/covers/how-boris-uses-claude-code.webp
poster:
  wide: ../../../assets/how-boris-uses-claude-code/poster-wide.webp
  tall: ../../../assets/how-boris-uses-claude-code/poster-tall.webp
  alt: "12 条技巧汇总。1. 95% 的工作在 Projects 里做：同时推进几个 Project，布置大任务，由 Claude 调度子代理，需要帮助时再来找你；2. 所有东西都放在云端跑：做一点配置，Claude 就能无人值守地跑上几小时、几天、几周；3. 做什么都用 auto mode：用第二个 Claude 判断命令该不该放行。拦错了，运行 /permissions；4. 让 Claude 能检查自己的工作：创建一个名为 verify 的 skill，让它端到端地测试；5. 大量使用 routines：删死代码、修不稳定的测试、更新文档，都让它按计划定时做；6. 说想要什么，别规定太细：像对同事说话那样，给一个高层次的提示就行；7. 把工具和 MCP 交给 Claude：它看到的上下文和你一样，判断才会准；8. 把原则写进代码库：PRODUCT.md、DESIGN.md、SECURITY.md，让模型按你们的方式做事；9. 代码审查和批准自动化：审查、修测试、处理意见、批准 PR，大部分由 Claude 完成；10. 用 Claude 优化一切：给出明确的目标数字，让它不断迭代和测试，直到达标；11. 让 Claude 做讲解视频：用可交互的 artifact 和视频，从高层次上理解代码；12. 让它做你觉得太难的事：把想让它做的事再放大一号。现在做不到，过一两个月再试"
bilingual: true
source:
  title: This is how I use Claude Code today
  author: Boris Cherny
  url: https://x.com/bcherny/status/2135821781680509089
  site: X
  date: 2026-12-23
---

<div lang="en">

I created Claude Code in 2024. Since then, the team has shipped so many new features, and the model has become way more capable.

</div>

我在 2024 年做出了 Claude Code。从那以后，团队发布了非常多的新功能，模型的能力也强了许多。

<div lang="en">

A lot has changed since the last time I shared how I use Claude Code. The way I use it now is different than how I used it a year ago.

</div>

距离我上次分享自己怎么用 Claude Code，已经变了很多。我现在的用法和一年前不一样了。

<div lang="en">

So here goes. This is how I use Claude Code today.

</div>

那就开始吧。下面是我今天使用 Claude Code 的方式。

<div lang="en">

1/ I do 95% of my work in Projects, and 5% in Tag

</div>

## 1/ 我 95% 的工作在 Projects 里做，5% 在 Tag 里做

<div lang="en">

In the past, I used a bunch of terminal tabs with many checkouts of the same repo, cycling between them to keep my Claudes unblocked. But those of us used to working like that know it can become tedious: it fragments your attention, and you spend all your time switching between tabs rather than doing the work.

</div>

以前，我会开一堆终端标签页，把同一个仓库检出很多份，在它们之间来回切换，好让我的那些 Claude 不被卡住。但习惯这样干活的人都知道，这会变得很磨人：注意力被切碎，时间都花在切换标签页上，而不是真正做事。

<div lang="en">

Projects help with this, and are my favorite way to write code these days. I work on a few Projects at a time, and I give them big tasks (like "build a local egress proxy" in the screenshot). Claude then orchestrates subagents to do the work, and bubbles up to me when it needs help. It does more work at a time than a single session would have, so I don't need to constantly unblock it.

</div>

Projects 能解决这个问题，也是我现在最喜欢的写代码方式。<mark>我同时推进几个 Project，给它们布置大任务</mark>（比如截图里的“做一个本地出站代理”）。<mark>然后由 Claude 调度 subagent（子代理）去干活，需要帮助时再来找我。</mark>它一次能做的事比单个会话更多，所以我不需要不停地去给它疏通。

<div lang="en">

When I'm not using Projects, I use Tag in Slack. I don't use CLI much anymore, though many colleagues still prefer it. There's no one size fits all approach -- everyone is different.

</div>

不用 Projects 的时候，我就在 Slack 里用 Tag。我现在不怎么用 CLI 了，不过很多同事仍然更喜欢它。没有一种方式适合所有人，每个人都不一样。

<div lang="en">

To try it, create a project from the Code tab in the Claude desktop app.

</div>

想试的话，在 Claude 桌面应用的 Code 标签页里新建一个 project。

![Claude 桌面应用里的一个 Project，名为 CC Sandboxing：左边是 Claude 汇总的一夜工作和待批准的 PR 列表，右边是一项正在等 Boris 答复的任务](../../../assets/how-boris-uses-claude-code/1.jpg)

<div lang="en">

2/ I run everything in the cloud

</div>

## 2/ 我把所有东西都放在云端跑

<div lang="en">

Two years ago, the magic of Claude Code was that it ran locally. But over time, I hit a bunch of pain points: I had to keep my laptop open, I had to maintain multiple local checkouts and remember to clean up old git worktrees, I had to deal with my laptop crashing from too many parallel tsc's.

</div>

两年前，Claude Code 的神奇之处在于它在本地运行。但时间一长，我碰到了一堆痛点：笔记本得一直开着；要维护多份本地检出，还得记得清理旧的 git worktree；并行的 tsc 太多，笔记本会崩溃。

<div lang="en">

About six months ago I switched all my work to running in the cloud and haven't looked back. After a bit of setup, the pain was gone, and Claude could run for hours, days, and weeks unattended without me having to babysit it.

</div>

大约六个月前，我把所有工作都换到云端运行，再也没有回头。<mark>做一点配置之后，这些痛点就消失了，Claude 可以无人值守地跑上几小时、几天、几周</mark>，不用我在旁边看着。

<div lang="en">

I still use local sessions for local-only tasks (eg. debugging slow wifi, cleaning up my hard drive), but everything else happens in the cloud.

</div>

只能在本地做的事，我仍然用本地会话（例如排查 wifi 变慢、清理硬盘），其他一切都在云端进行。

![“Runs on”菜单，可选 Cloud、Local 和 Other machines，当前选中 Cloud](../../../assets/how-boris-uses-claude-code/2.png)

<div lang="en">

3/ I use auto mode for everything

</div>

## 3/ 我做什么都用 auto mode

<div lang="en">

If you get tired of clicking yes, yes, yes when Claude asks you whether it can run a command, auto mode is the answer. It uses a second Claude to decide whether or not a tool call should be allowed. It lets Claude run for much longer without needing you to babysit it.

</div>

如果你厌倦了 Claude 每次问能不能运行某个命令时都要点“是、是、是”，auto mode（自动模式）就是答案。<mark>它用第二个 Claude 来判断一次工具调用该不该放行</mark>，让 Claude 能连续运行久得多，不需要你在旁边看着。

<div lang="en">

Auto mode is free, and included by default with all plans. These days, it is quite good at allowing the commands you would have allowed without rejecting commands unnecessarily.

</div>

auto mode 是免费的，所有套餐都默认包含。如今它已经相当擅长放行那些你本来就会同意的命令，不会无谓地拒绝。

<div lang="en">

It also gets smarter the more you use it. When auto mode does block something it shouldn't have, run /permissions to tell auto mode to allow it this time, or every time going forward.

</div>

它还会越用越聪明。<mark>如果 auto mode 拦下了不该拦的东西，运行 /permissions</mark>，告诉它这一次放行，或者以后每次都放行。

<div lang="en">

<https://claude.com/resources/articles/auto-mode-default-in-claude-code>

</div>

<https://claude.com/resources/articles/auto-mode-default-in-claude-code>

<div lang="en">

4/ I give Claude a way to check its work

</div>

## 4/ 我给 Claude 一个检查自己工作的办法

<div lang="en">

This might be the one tip that is still as relevant today as it was a year ago.

</div>

这可能是唯一一条今天和一年前同样适用的技巧。

<div lang="en">

It's super important that Claude has a way to test its work end-to-end, whether that's the iOS simulator built into the Claude Desktop app, or the Claude Chrome extension so it can click around your website, or a way to start a Docker container with your service running.

</div>

<mark>让 Claude 有办法端到端地测试自己的工作，这一点极其重要</mark>，不管是用 Claude 桌面应用内置的 iOS 模拟器，还是用 Claude Chrome 扩展让它在你的网站上四处点击，或者是有办法启动一个运行着你的服务的 Docker 容器。

<div lang="en">

Your results will be way better if Claude can verify its work. That way it can spot bugs, test edge cases, and fix visual inconsistencies.

</div>

如果 Claude 能验证自己的工作，结果会好得多。这样它就能发现 bug、测试边界情况、修正视觉上的不一致。

<div lang="en">

The best way to do this is to create a skill called "verify" with instructions. Put the skill in the relevant .claude/skills/ folder. You can have as many of these as you want in your codebase, and they can even nest. Claude will know to reach for the right one.

</div>

<mark>最好的做法是创建一个名为“verify”的 skill，把操作说明写进去</mark>，放在相应的 .claude/skills/ 文件夹里。代码库里想放多少个都行，甚至可以嵌套。Claude 会知道该用哪一个。

![终端里显示的 verify skill：先构建 CLI，再想办法把改动弄坏，最后说明跑了什么、看到了什么](../../../assets/how-boris-uses-claude-code/4.jpg)

<div lang="en">

5/ I use routines a ton

</div>

## 5/ 我大量使用 routines

<div lang="en">

Routines are a way for Claude to do work on a schedule, without you having to check in. I use routines for a whole bunch of maintenance-style tasks every week:

</div>

<mark>routines（例行任务）让 Claude 按计划定时干活，不需要你来过问。</mark>我每周用 routines 做一大堆维护类的工作：

<div lang="en">

- Deleting dead code
- Fuzzing the app to find crashes
- Inlining shipped experiments
- Fixing flaky tests
- Optimizing CI speed
- Reducing bundle size
- Keeping docs up to date
- etc.

</div>

- 删除死代码
- 对应用做模糊测试，找出崩溃
- 把已经上线的实验直接并入代码
- 修复不稳定的测试
- 优化 CI 速度
- 减小打包体积
- 让文档保持最新
- 等等

<div lang="en">

To start a routine, just ask Claude or Tag. You don't have to spend a long time crafting the perfect prompt -- Claude will get what you mean.

</div>

要开始一个 routine，直接跟 Claude 或 Tag 说就行。不必花很长时间打磨完美的提示词，Claude 会明白你的意思。

<div lang="en">

6/ I tell Claude what I want, but am not too prescriptive

</div>

## 6/ 我告诉 Claude 我想要什么，但不会规定得太细

<div lang="en">

With older models you had to tell Claude exactly what you want, step by step, and to monitor progress carefully. If you didn't, it would not do what you want it to.

</div>

用以前的模型时，你得一步一步告诉 Claude 你到底要什么，还要仔细盯着进度。不这样做，它就不会照你想的来。

<div lang="en">

Nowadays, just give Claude a high level prompt the way you would a coworker. For example, say you want Claude to fix your flaky tests.

</div>

如今，<mark>只要像对同事说话那样，给 Claude 一个高层次的提示就行</mark>。举个例子，假设你想让 Claude 修复那些不稳定的测试。

<div lang="en">

Bad prompt: "audit every unit test in tests/unit/ and run them 5 times to find flaky tests. record results in results.txt. then start a new agent to check each result. then give me the list so I can confirm and tell you which tests to fix."

</div>

不好的提示词：“检查 tests/unit/ 里的每一个单元测试，各跑 5 遍，找出不稳定的测试。把结果记录到 results.txt。然后启动一个新的 agent 检查每条结果。然后把清单给我，我来确认并告诉你该修哪些测试。”

<div lang="en">

Good prompt: "fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."

</div>

好的提示词：<mark>“把我们所有不稳定测试的根本原因都修掉。用 ci 的数据来找出它们。要彻底。每周做一次。”</mark>

<div lang="en">

7/ I give Claude my tools and MCPs

</div>

## 7/ 我把自己的工具和 MCP 交给 Claude

<div lang="en">

Often when Claude makes the wrong call or isn't looking at the big picture, it's because it doesn't have enough context. In each case, I ask: what is the context Claude would have needed to do this better?

</div>

很多时候，Claude 判断失误或者没有看到全局，是因为它没有足够的上下文。每次遇到这种情况，我都会问：<mark>Claude 当时需要什么上下文，才能把这件事做得更好？</mark>

<div lang="en">

Over time, I've ended up with a few MCPs that Claude Code has access to in every session: Github, Datadog, Slack, BigQuery, Google Docs, and a few others. These are the tools we use at work, and by giving them to Claude, it sees the same context I do.

</div>

久而久之，我固定下来几个 MCP，让 Claude Code 在每个会话里都能访问：Github、Datadog、Slack、BigQuery、Google Docs，还有另外几个。这些是我们工作中用的工具，<mark>把它们交给 Claude，它看到的上下文就和我一样</mark>。

<div lang="en">

Configure your MCPs here: <https://claude.ai/code#settings/plugins/yours>

</div>

在这里配置你的 MCP：<https://claude.ai/code#settings/plugins/yours>

<div lang="en">

8/ I document product principles, design principles, and threat models in the code

</div>

## 8/ 我把产品原则、设计原则和威胁模型写进代码库

<div lang="en">

Another piece of context that I have been finding increasingly important are the set of principles we use to build each product. I have started experimenting with putting these in my repos:

</div>

还有一类上下文，我发现越来越重要，就是我们打造每个产品时所依据的那套原则。我已经开始尝试把它们放进我的仓库：

<div lang="en">

- docs/PRODUCT.md
- docs/DESIGN.md
- docs/SECURITY.md

</div>

- docs/PRODUCT.md
- docs/DESIGN.md
- docs/SECURITY.md

<div lang="en">

These are a useful way to share principles between team members and Claude, so that the model does things our way rather than the way it assumes a product should work.

</div>

团队成员之间、团队和 Claude 之间，都可以靠这些文件来共享原则，<mark>让模型按我们的方式做事，而不是按它以为产品应有的样子去做</mark>。

<div lang="en">

Threat models are especially useful, since without them, Claude can assume the worst and be overly conservative. By clearly documenting what you care about from a security point of view, Claude tends to make much better decisions.

</div>

威胁模型尤其有用，因为没有它，Claude 可能会作最坏的假设，变得过于保守。<mark>把你在安全方面在意什么写清楚，Claude 的决策往往会好得多。</mark>

<div lang="en">

9/ I automate my code review, stewarding, and approvals

</div>

## 9/ 我把代码审查、PR 跟进和批准都自动化了

<div lang="en">

At Anthropic, most of our code reviews, stewarding (fixing tests and builds and resolving review comments so that a PR can land), and PR approvals are done by Claude. This not only reduces the review burden for people, but somewhat surprisingly, it also improves reliability and quality, since Claude's reviews are more thorough than a person's would have been.

</div>

在 Anthropic，<mark>大部分代码审查、PR 跟进（修复测试和构建、处理审查意见，让 PR 能够合入）和 PR 批准都由 Claude 完成</mark>。这不仅减轻了人的审查负担，而且有点出人意料的是，它还提高了可靠性和质量，因为 Claude 的审查比人来做更彻底。

<div lang="en">

You can decide what effort level to use, or run review in your session with "/code-review medium" (or whatever effort). For a cheap and fast review use low effort. Personally I run all my reviews in CI, but some people prefer doing it as part of their Code session.

</div>

你可以决定用哪个 effort（投入程度）级别，也可以在会话里用“/code-review medium”（或任何级别）运行审查。想要便宜又快的审查，就用 low。我个人所有的审查都在 CI 里跑，不过有些人更喜欢把它放在 Code 会话里做。

<div lang="en">

More about how we do it here: <https://claude.dev/blog/solving-code-review-at-anthropic/>

</div>

我们具体怎么做，详见：<https://claude.dev/blog/solving-code-review-at-anthropic/>

<div lang="en">

More about Code Review: <https://claude.com/product/code-review>

</div>

关于 Code Review 的更多信息：<https://claude.com/product/code-review>

<div lang="en">

10/ I use Claude to optimize all the things

</div>

## 10/ 我用 Claude 优化一切

<div lang="en">

Since Opus 4.8, I've found Claude to be excellent at optimization. I use this all over the place, from speeding up CI time, to reducing bundle sizes, to improving product performance. It's especially important to combine this with #4, so Claude can profile and test its work end to end.

</div>

从 Opus 4.8 开始，我发现 Claude 非常擅长做优化。我到处都在用它，从加快 CI、减小打包体积，到提升产品性能。<mark>把这一条和第 4 条结合起来尤其重要</mark>，这样 Claude 就能端到端地做性能分析、测试自己的工作。

<div lang="en">

Examples:

</div>

例子：

<div lang="en">

- "optimize 90th percentile ci time to be \<5 mins, and keep tuning it weekly"
- "make it so when I click the blue button the page loads in \<500ms. keep iterating and testing till you hit that"

</div>

- “把 ci 时间的第 90 百分位优化到 5 分钟以内，并且每周持续调优”
- <mark>“做到我点击蓝色按钮后，页面在 500ms 内加载完。不断迭代和测试，直到达标”</mark>

<div lang="en">

11/ I love asking Claude for explanatory videos and artifacts

</div>

## 11/ 我喜欢让 Claude 做讲解视频和 artifact

<div lang="en">

When I work in new codebases or have Claude build complex systems, I like using interactive artifacts and videos to get a high level understanding of the code. Claude is really good at generating these! It feels like pairing with someone on a whiteboard. I can ask follow-up questions so Claude can explain tradeoffs, key decisions, core systems, etc.

</div>

在新的代码库里工作，或者让 Claude 构建复杂系统时，<mark>我喜欢用可交互的 artifact 和视频，从高层次上理解代码</mark>。Claude 非常擅长生成这些！感觉就像和人一起站在白板前讨论。我可以接着追问，让 Claude 解释各种取舍、关键决策、核心系统等等。

<div lang="en">

I often include these artifacts in code reviews and share them with coworkers to discuss technical designs, too.

</div>

我也经常把这些 artifact 放进代码审查里，还会分享给同事，用来讨论技术设计。

<div lang="en">

Here's an example from one of my open source repos: <https://claude.ai/code/cshk_01VZTty5FLrbx8apND1fHQ1ZV71VoPrsZAZu2qhLPSMsGz>

</div>

这是我的一个开源仓库的例子：<https://claude.ai/code/cshk_01VZTty5FLrbx8apND1fHQ1ZV71VoPrsZAZu2qhLPSMsGz>

<video controls playsinline preload="none" poster="/videos/how-boris-uses-claude-code.jpg" src="/videos/how-boris-uses-claude-code.mp4" aria-label="Claude 为 json-schema-to-typescript 仓库制作的讲解视频"></video>

<div lang="en">

12/ I ask Claude for things that I think are too hard

</div>

## 12/ 我让 Claude 做那些我觉得太难的事

<div lang="en">

Ok, final tip, and this is one I think people get wrong the most. Many of us use LLMs the same way we did when we started. But the thing is, Claude is getting smarter every couple of months, each time a new model comes out! The kind of work you can ask Opus 5.6 for looks nothing like the small tasks that Opus 4 could do.

</div>

好，最后一条，也是我认为人们最常弄错的一条。我们很多人使用 LLM 的方式，还和刚开始用的时候一样。但问题是，每隔几个月，每当有新模型发布，Claude 都会变得更聪明！你现在能让 Opus 5.6 做的那类工作，和 Opus 4 当年能做的小任务完全不是一回事。

<div lang="en">

The next time you prompt Claude, try to ask it for an even bigger version of what you want it to do. Instead of fixing a test, have it fix all the tests and keep them fixed. Instead of fixing a bug, have it monitor your feedback queue and fix and verify each bug. Instead of building a small part of a system, have it design and build the whole thing, keeping you in the loop on key architectural decisions so you can guide it.

</div>

<mark>下次给 Claude 写提示词时，试着把你想让它做的事再放大一号。</mark>不要只让它修一个测试，让它修好所有测试，并且一直保持不坏。不要只让它修一个 bug，让它盯着你的反馈队列，逐个修复并验证每个 bug。不要只让它搭建系统的一小部分，让它设计并构建整个系统，在关键的架构决策上随时让你参与，由你来把方向。

<div lang="en">

And if Claude can't do it yet, just try again in a month or two. You might be pleasantly surprised.

</div>

<mark>如果 Claude 现在还做不到，过一两个月再试一次就好。</mark>你可能会有惊喜。

<div lang="en">

Hope this was helpful! What are your tips for using Claude Code?

</div>

希望这些对你有帮助！你有哪些使用 Claude Code 的技巧？
