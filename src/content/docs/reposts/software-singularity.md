---
title: 我们正在进入软件奇点
description: 从机器码、高级语言到提示词，写软件的摩擦一再下降。当构建比规划还快，限制就不再是代码。
date: 2026-12-22
cover: ../../../assets/covers/leap.svg
bilingual: true
tableOfContents: false
source:
  title: We are entering the software singularity
  author: Boris Cherny
  url: https://borischerny.com/ai/2026/12/21/software-singularity.html
  site: borischerny.com
  date: 2026-12-21
---

1948 年，软件时代开始了。最早是机器码：我们把虚拟的指令载入计算机内存来编程，不必再像此前几十年那样使用实体的打孔卡和开关。接着我们造出了第一批高级语言，它们在之后几十年里越来越精巧：从 COBOL 到 Prolog，再到 Python、Haskell、Java，以及其间的每一个语言家族。现在，我们写提示词，由模型据此生成源代码。

<div lang="en">

In 1948, the era of software began. Starting with machine code, we began to program by loading virtual instructions into a computer’s memory rather than using physical punch cards and switches as we had done in the decades prior. We then built the first high level languages, which increased in sophistication over the coming decades: from COBOL, to Prolog, to Python and Haskell and Java and every language family in between. Now, we write prompts that the model uses to generate source code.

</div>

如果按语言把[“所有程序”画成一张图](<https://claude.ai/code/cshk_01VZTty4Yxz4ZChr33PmboDWT8MSEt2pkYuJSayKAV7jby>)，就能比较不同时期表达同一个程序需要多少代码。横轴是该语言问世的年份。

<div lang="en">

If we [plot the universe of programs](<https://claude.ai/code/cshk_01VZTty4Yxz4ZChr33PmboDWT8MSEt2pkYuJSayKAV7jby>) by language, we can compare how much code it takes to represent a given program over time. The x-axis represents the year the language was introduced.

</div>

![不同年代的语言表达同一批程序所需的字符数：从机器码、高级语言到提示词，一路下降](../../../assets/software-singularity/dots.webp)

这张图只是粗略地反映了我所说的*摩擦*，经济学家可能会叫它*交易成本*：一个人想要某样东西，到机器把它做出来，中间的那部分损耗。从这个角度看，软件编程有三个截然不同的时代：

<div lang="en">

This is an imperfect proxy for what I call *friction*, or economists might call *transaction cost*: the overhead between what a person wants and a machine doing it. Looking at it through this lens, there are three distinct eras of software programming:

</div>

1. 机器码与汇编（1948–1957）
2. 高级语言（1957–2024）
3. 用提示词驱动 AI（2024 至今）

<div lang="en">

1. Machine code and assembly (1948–1957)
2. High level languages (1957–2024)
3. Prompting AI (2024–present)

</div>

比起计算机硬件的 0 和 1，高级语言更接近英语。和汇编相比，把一个程序变成现实的摩擦下降了一个数量级：写出能用的软件，敲的键更少了，需要的专门教育和领域知识也更少了。一部分苦活交给了编译器，程序员的产出随之提高。同时，更高的抽象层次让更多人能够进入这一行。对程序员的需求因此上升，世界上的软件数量急剧膨胀，人们也更容易想到用软件去解决范围大得多的问题。在大半个世纪里，软件从一项专注于政府和科研的小众技术，成长为支撑现代生活大部分领域的东西，从交通、金融，到医疗、商业和娱乐。然而，绝大多数本可以用软件解决的问题并没有被解决，因为世界上的程序员仍然相对太少。很多时候，成本实在太高，不值得去做。

<div lang="en">

High level languages were closer to English than to the ones-and-zeros of computer hardware. Coming from Assembly, the friction it cost to will a program into existence dropped by an order of magnitude: not only did it take less keystrokes to build working software, but it also required less specialized education and domain expertise. By offloading some of the hard work to the compiler, programmers became more productive. At the same time, the higher level of abstraction made the field accessible to more people. This increased the demand for programmers and ballooned the volume of software in the world, in turn making it easier to reach for software as the solution to a much broader set of problems. Over the better part of a century, software grew from being a niche technology focused on government and research, to becoming something that powers most of modern life, from transportation, to finance, to health care, commerce, and entertainment. And yet, the vast majority of problems that could be solved with software were not, because there were still relatively few programmers in the world. Much of the time, the cost was simply too high to be worth it.

</div>

![历年来世界上会编程的人数，用星球大小表示：1955 年 1,200 人，2025 年 4,700 万人，提示词时代可能是 83 亿人](../../../assets/software-singularity/planets.webp)

几年前，摩擦*又一次*开始下降，又是一个数量级，因为 LLM 已经强大到可以让我们通过提示词来创造程序，而不必手写源代码。摩擦还在继续下降：今天写一个程序需要的提示词，比一年前更少。模型能够独立完成的任务长度，以熟练人类所需的时间计算，2025 年 3 月[大约是五十分钟](<https://arxiv.org/html/2503.14499v1>)，现在[大致是三十到四十小时](<https://metr.org/blog/2026-11-20-q4-2026-capability-update/>)，实际使用中往往还要长得多。我们从硬件走到机器码，再到高级语言，再到 agent，再到[管理 agent 的 agent](<https://code.claude.com/docs/en/claude-projects>)。

<div lang="en">

A few years ago, friction began to drop *again*, by another order of magnitude, as LLMs became powerful enough to enable us to create programs through prompting rather than writing source code by hand. The friction continues to drop: it takes less prompting to write a program today than it did a year ago. The length of task a model can finish on its own, measured in skilled human time, was [about fifty minutes](<https://arxiv.org/html/2503.14499v1>) in March 2025 and is now [roughly thirty to forty hours](<https://metr.org/blog/2026-11-20-q4-2026-capability-update/>), and often significantly longer in practice. We have gone from hardware, to machine code, to high level languages, to agents, to [agents managing agents](<https://code.claude.com/docs/en/claude-projects>).

</div>

模型越来越会写代码，因此整个行业里由它们写的代码占比也越来越高。Claude Code 在 2025 年 2 月发布时，Anthropic 合并的代码中只有百分之几是 Claude 写的。十五个月后，这个比例超过了 80%。今天已经接近 [100%](<https://www.youtube.com/watch?v=Ghu6Od2nCuA>)，而我自己有一年多没有手写过一行代码了。在 Google，新代码中由 AI 编写的比例在大约一年半里[增长到原来的三倍，达到四分之三](<https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated>)。由 LLM 编写更多代码，[正在](<https://techcrunch.com/2026/02/12/spotify-says-its-best-developers-havent-written-a-line-of-code-since-december-thanks-to-ai/>)[整个](<https://www.fool.com/earnings/call-transcripts/2026/05/05/shopify-shop-q1-2026-earnings-transcript/>)[行业](<https://techcrunch.com/2026/05/08/airbnb-says-ai-now-writes-60-of-its-new-code/>)[变得](<https://www.carscoops.com/2026/04/gm-ai-autonomy-code/>)[越来越普遍](<https://cointelegraph.com/news/over-95-of-coinbases-code-is-now-written-with-ai>)。

<div lang="en">

Models are becoming better at writing code, and as a result, they are writing an increasing percentage of the code across the industry. When Claude Code launched in February 2025, Claude wrote a low single-digit percentage of the code merged at Anthropic. Fifteen months later, it wrote more than 80%. Today it’s nearly [100%](<https://www.youtube.com/watch?v=Ghu6Od2nCuA>), and I haven’t written a line by hand in over a year. At Google, the share of new code written by AI [tripled, to three-quarters](<https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated>), in about a year and a half. LLMs writing more of the code has become [increasingly](<https://techcrunch.com/2026/02/12/spotify-says-its-best-developers-havent-written-a-line-of-code-since-december-thanks-to-ai/>) [common](<https://www.fool.com/earnings/call-transcripts/2026/05/05/shopify-shop-q1-2026-earnings-transcript/>) [across](<https://techcrunch.com/2026/05/08/airbnb-says-ai-now-writes-60-of-its-new-code/>) [the](<https://www.carscoops.com/2026/04/gm-ai-autonomy-code/>) [industry](<https://cointelegraph.com/news/over-95-of-coinbases-code-is-now-written-with-ai>).

</div>

写代码的摩擦下降，软件开发的节奏随之加快。在 Anthropic，一名产品工程师的产出，相当于几年前 [10 到 100](<https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm#:~:text=the%20preceding%20quarter.-,Operating,-Efficiency>) 名工程师的产出，而且产出的增长速度本身也在加快（这里说的不是[模型研究](<https://www.anthropic.com/institute/recursive-self-improvement>)的加速，而是我们为自己和客户开发产品的速度）。即使代码产量更高了，交付后的缺陷却[大幅减少](<https://claude.dev/blog/solving-code-review-at-anthropic/>)，可靠性和性能也因此得到改善。过去一年里，我们当中很多人已经不再手动编写、调试和优化代码；把代码一步步送上生产环境的过程，也越来越自动化。Claude Code 是用 Claude 写的，我们把代码发布到生产环境的工具也是。

<div lang="en">

As the friction to write code declines, so the pace of software development accelerates. At Anthropic, the output of one product engineer is what the output of [10-100](<https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm#:~:text=the%20preceding%20quarter.-,Operating,-Efficiency>) engineers used to be a couple of years ago, and the rate of increase in output is itself accelerating (this is not a statement about acceleration in [model research](<https://www.anthropic.com/institute/recursive-self-improvement>), but rather the pace of development of the products that we build for ourselves and for customers). And even as we produce more code, shipped defects have [decreased substantially](<https://claude.dev/blog/solving-code-review-at-anthropic/>), and reliability and performance have improved as a result. Over the last year, many of us have stopped manually writing, debugging, and optimizing code; we have also increasingly automated the process of shepherding code to production. Claude Code is written using Claude, as is our tooling for releasing code to production.

</div>

走到这一步并不是一条直线。3 月，我发布了一个 bug，让 [Claude 变得健忘](<https://www.anthropic.com/engineering/april-23-postmortem>)，持续了两周。这个改动通过了我们所有的人工检查和自动检查。事后我们把全部代码都放进视野，重新跑了一遍审查，Opus 4.6 仍然没有发现它，而十周后发布的 Opus 4.7 发现了。从高级语言走向提示词的路上，我经历过许多这样的失误；每一次失败都是一个测试用例，我会检查它、反复改进，并把解决办法自动化，让它不再发生。

<div lang="en">

Getting there was not a straight path. In March I shipped a bug that [made Claude forgetful](<https://www.anthropic.com/engineering/april-23-postmortem>) for two weeks, a change that made it past every human and automated check we had. When we replayed the review afterward with all of the code in view, Opus 4.6 still missed it, and Opus 4.7, released ten weeks later, caught it. I have experienced many such mistakes on the road from high level languages to prompting; each failure is a test case that I examine, iterate on, and automate the solution for so that it does not happen again.

</div>

![一个人能撬动的力量：语言、印刷机、软件、AI，一个比一个大](../../../assets/software-singularity/leverage.webp)

产品开发之所以加速，部分原因是我们不断找出并解决各个环节的瓶颈：[设计](<https://claude.com/product/design>)、[编码](<https://claude.com/product/claude-code>)、[权限提示](<https://claude.com/resources/articles/auto-mode-default-in-claude-code>)、[代码审查](<https://claude.com/product/code-review>)、[代码合并](<https://code.claude.com/docs/en/approvals>)、[安全审查](<https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code>)，以及其他流程。因为我们的基础设施是用代码表达的，模型就有了双重杠杆：它既写代码，又通过更好的基础设施，让这些代码更快、更便宜地送到用户手里。提速也有很大一部分来自文化：在 Anthropic，个人有权尝试新想法，有权提出并负责大块的产品领域和业务线，做事时很少有不必要的繁文缛节和官僚流程。于是，一个人负责的工作范围正在迅速扩大：过去需要几十名甚至几百名工程师的产品和功能，现在常常由一两名工程师负责。非常小的团队，有时只有一两个人，正在构建新的[编程语言](<https://github.com/anthropics/rattle>)、[浏览器](<https://github.com/senko/swb>)和[操作系统](<https://omarchy.org/>)（它们属于我们这个行业造过的最复杂的软件）。在越来越多的领域里，我们得不断去找更难的问题交给模型。

<div lang="en">

The acceleration in product development is driven partly by repeatedly identifying and resolving bottlenecks across [design](<https://claude.com/product/design>), [coding](<https://claude.com/product/claude-code>), [permission prompts](<https://claude.com/resources/articles/auto-mode-default-in-claude-code>), [code review](<https://claude.com/product/code-review>), [merging code](<https://code.claude.com/docs/en/approvals>), [security review](<https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code>), and other processes. Because our infrastructure is expressed in code, the model is double-leveraged: it both writes the code, and makes it even faster and cheaper to deliver that code to users via better infrastructure. Much of the speed-up is also cultural: at Anthropic, individuals are empowered to experiment with new ideas, to propose and own large product areas and business lines, and to do their work with little unnecessary red tape and bureaucracy. As a result, the scope of work that a single person owns is rapidly expanding: it is often the case that one or two engineers own products and features that previously would have required dozens or hundreds of engineers. Very small teams, sometimes just one or two people, are building new [programming languages](<https://github.com/anthropics/rattle>), [browsers](<https://github.com/senko/swb>), and [operating systems](<https://omarchy.org/>) (these are some of the most complex kinds of software we have built, as an industry). In a growing number of domains, we have to keep finding harder problems to give the model.

</div>

构建软件遇到的摩擦变少，完成工作所需的时间也在急剧缩短。过去，我参与的软件项目以周、月、年来计算。大型新产品、重大的基础设施迁移和新系统，有时需要几百甚至几千名工程师花上很多年。现在，一个项目要花这么久已经极为罕见。过去几百名工程师花几年做的事，现在几名工程师花几个[月](<https://www.anthropic.com/research/migrating-api-to-rust>)就能做完。从想法到上线的距离还在继续缩短。我在自己的工作里看到这一点，在同事的工作里看到这一点，也在和朋友、[客户](<https://www.salesforce.com/news/stories/how-engineering-became-agentic/>)以及 [CTO](<https://claude.com/office-hours>) 们的交谈中听到这一点。

<div lang="en">

As building software hits less friction, the time it takes to complete work is collapsing. In the past, I worked on software projects that were measured in weeks, months, and years. Large new products, major infrastructure migrations and new systems – these sometimes took hundreds or thousands of engineers many years to complete. Now, it is vanishingly rare for a project to take this long. What took hundreds of engineers several years now takes a handful of engineers a few [months](<https://www.anthropic.com/research/migrating-api-to-rust>). The distance from idea to production continues to shrink. I see this in my own work, my colleagues’ work, and hear this in conversations with friends, [customers](<https://www.salesforce.com/news/stories/how-engineering-became-agentic/>), and [CTOs](<https://claude.com/office-hours>).

</div>

例外仍然存在：有些大型基础设施项目依然要花很多个月；影响大量用户、或者需要多个团队协调的重大产品改动，也仍然可能耗时很久。多数情况下，拖慢进度的是与非工程部门、其他团队和组织之间的协调，或者公司自身的流程。在某些情况下，要引导模型写出正确的代码、连贯的系统和好用的产品，仍然需要大量人力。这也是我自己感到吃力的地方，我预计更先进的模型很快会改善它。

<div lang="en">

There are still exceptions: some large infrastructure projects continue to take many months to complete; significant product changes impacting many users, or requiring coordination across many teams, can still take a long time. In most cases the slowdown is caused by coordination with non-engineering functions, other teams and organizations, or a company’s own processes. In some cases, it still requires significant human effort to steer the model to produce the correct code and coherent systems and usable products – this is something that I struggle with, and expect will soon be improved by more advanced models.

</div>

![逼近事件视界](../../../assets/software-singularity/inside.webp)

看清前方正变得越来越难。刚组建 Claude Code 团队时，我们会做六个月的路线图，规划产品的方向。第一份路线图用了 4 到 6 个月完成；下一份用了 2 到 3 个月；再下一份是一个月；后来我们放弃了长期路线图，转而专注于改进我们的*流程*：怎样迭代，怎样弄清楚下一步该做什么。作为一个团队，我们设定目标，商定共同的做法，然后由个人和小组自己决定怎么到达那里。我越来越发现，构建软件所需的大部分工作已经不再是写代码，而是*说清楚*应该构建什么：产品要解决的问题、高层的系统设计、验证假设的流程。一旦能把这些讲明白，我们就把执行交给 Claude 去构建，自己去构想下一个大主意。

<div lang="en">

It is becoming harder to see ahead. When I started the Claude Code team, we built six-month roadmaps to plot the course for where the product is going. Our first roadmap took 4-6 months to complete; the one after took 2-3 months; then one month; we have since given up on long-term roadmapping, and instead focus on improving our *process* for iterating and figuring out what to build next. As a team we set a goal, agree on a shared approach, then we leave it up to individuals and sub-teams to decide how to get there. I am increasingly finding that most of the work it takes to build software is no longer the coding; rather, it is *articulating* what should be built: the product problem, the high level system design, the process for verifying assumptions. Once we can clearly state these, we hand off execution to Claude to build while we dream up the next big idea.

</div>

我常常问自己，未来的软件会是什么样子。想象一下，向 1950 年的程序员解释 Chromium，或者向 1970 年代的游戏开发者解释《侠盗猎车手》。因为抽象层次还没有堆到足够高，又因为创造软件是一个缓慢而繁琐的过程，当时的人很难想象这样的大型应用，更不用说市场会需要更多的互联网应用和家用电子游戏。我也会想，怎么向我的祖父解释（他是六七十年代的程序员）：如今靠提示词，不是工程师的人也能在眨眼之间写出自己想要的软件。随着我们沿着抽象的阶梯往上走，我们有了一种新的、更高级的语言来表达代码，而它原来就是英语（或者日语、西班牙语……）！这两件事在几十年前听起来一定都不可能。十年之后，会有什么今天听起来不可能的东西存在呢？

<div lang="en">

I often find myself asking what the software of the future will look like. Imagine explaining Chromium to a programmer in 1950, or Grand Theft Auto to a game developer in the 1970s – because the level of abstraction had not yet been built up enough, and because creating software was a slow and tedious process, it was hard to imagine large-scale applications like these, let alone the market demanding more internet applications and home video games. I also think about explaining to my grandfather – a programmer in the 60’s and 70’s – how prompting now makes it possible for non-engineers to write the software of their choosing in the blink of an eye. As we’ve moved up the abstraction ladder, we have a new higher level language to express code, and it turns out that it’s English (or Japanese, or Spanish, …)! Both of these ideas must have sounded impossible a few decades ago. What will exist a decade from now that sounds impossible to us today?

</div>

作为程序员，很容易陷在日常事务里。但退一步看，过去这几年是一次相变。一个小团队可以做多出一个数量级的工作，快上一个数量级，去挑战最难的软件项目。而在过去，如果团队太小，或者没有合适的教育和经验，这些项目根本够不着。前方越来越难看清，因为等我们能想象出它的时候，已经可以直接把它造出来了。每一天，我都觉得限制不再是代码，而是我自己想象下一步的能力。

<div lang="en">

It is easy to get caught up in the day-to-day as a programmer, but stepping back, the last couple of years have represented a phase shift. A small team can do an order of magnitude more work, an order of magnitude faster, tackling the hardest possible software projects that in the past were inaccessible if your team was too small, or if you didn’t have the right education or experience. It is becoming harder and harder to see what is ahead because by the time we can imagine it, we can simply build it. Every day, it feels like the limit is no longer the code – it is my own ability to imagine what’s next.

</div>

我们正在进入软件奇点：构建软件比规划软件更快的那个临界点。这个概念比 [Good](<https://gwern.net/doc/ai/1966-good.pdf>)、[Vinge](<https://edoras.sdsu.edu/~vinge/misc/singularity.html>)、[Kurzweil](<https://www.thekurzweillibrary.com/images/SingularityisNear_Chapter1.pdf>) 和 [Hanson](<https://spectrum.ieee.org/economics-of-the-singularity>) 所说的奇点更窄。它不要求机器比我们更聪明，只要求机器把想法变成可用软件的速度，快过我们决定下一步做什么的速度。也许，它就是一场更普遍的奇点正在形成的第一个证据。

<div lang="en">

We are entering the software singularity: the point at which software becomes faster to build than to plan. It is a narrower idea than the singularity of [Good](<https://gwern.net/doc/ai/1966-good.pdf>), [Vinge](<https://edoras.sdsu.edu/~vinge/misc/singularity.html>), [Kurzweil](<https://www.thekurzweillibrary.com/images/SingularityisNear_Chapter1.pdf>), and [Hanson](<https://spectrum.ieee.org/economics-of-the-singularity>). It doesn’t require machines smarter than we are, only ones that can turn an idea into working software faster than we can decide what comes next. And perhaps, it is the first evidence of a general singularity in the making.

</div>

接下来会发生什么？这取决于我们所有人。

<div lang="en">

What comes next? That is up to all of us.

</div>
