---
title: "所有代码都是垃圾（我写的除外）"
description: "团队一个月合并一万多个 PR，大多不用人逐行细看。办法是把每次纠正都变成一条自动检查，再让 AI 拿出录屏和截图，证明自己真的改好了。"
date: 2026-11-14
cover: ../../../assets/covers/poteto-pyramid.webp
talk:
  no: 4
  kind: 演讲
  show: "AI Engineer Code Summit"
  original: "All Code Is Slop (Except Mine)"
  duration: "17:31"
  youtube: "O_zcc6Xl12g"
  bilibili: { id: BV1qtWC6jE2e, label: 中英字幕 }
  start: 时间不多就先看这期，18 分钟讲完整套方法
  figures:
    - { value: "10,926", label: 团队 10 月合并的 PR }
    - { value: "约 0.5%", label: 合并后又被撤回的比例 }
    - { value: "99%", label: 被她禁掉的代码注释 }
  notes:
    - { t: "1:57", title: 一座倒过来的金字塔, text: 最该花时间的是最宽的那层：架构、类型、lint 和测试，结果是确定的。往下是验证。写给 AI 看的规则和文档放在最尖上，越少越好。 }
    - { t: "3:27", title: 代码库是一座花园, text: 临时绕过的写法和过时的代码，会被下一个 AI 当成惯例照抄，像杂草一样蔓延。先除草，它才有好样子可学。 }
    - { t: "5:26", title: 需要分寸的东西，干脆禁掉, text: React 的 useEffect 总被 AI 用错，她们自己的框架 Dune 就不许业务代码直接用它。这类问题从此不用再审。 }
    - { t: "8:20", title: 注释也禁了 99%, text: 注释会过期，也常被 AI 拿来给自己的将就找理由。换成 lint 规则，报错时直接告诉它该去修根本原因。 }
    - { t: "9:40", title: 看证据，不看代码, text: 让 AI 把应用跑起来，照着一份“功能地图”走一遍，交回录屏和截图。审查的对象从代码变成了这些证据。 }
    - { t: "13:24", title: 快了，也没有变糟, text: 10 月有 227 个人至少提交过一个 PR，稳定版大约每天发一次，被撤回的比例反而下降了。 }
    - { t: "15:11", title: 先别急着建“软件工厂”, text: 先加 lint、清掉旧写法、把验证做扎实，再接自动化。顺序反了，只会更快地产出垃圾。 }
  quote:
    t: "15:37"
    en: If your inner coding loop produces slop, then automating that loop just produces more slop.
    zh: 如果你写代码的内循环产出的是垃圾，把它自动化，只会产出更多垃圾。
  prompt: |-
    回看这次对话里我纠正过你的地方，挑出最可能再犯的一条。
    把它写成 lint 规则或测试，报错信息里说明正确的做法。
    先证明它能抓到刚才那个错误，再用它检查整个项目。
  sources:
    - { name: AI Engineer 演讲页和逐字稿, url: "https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine" }
---
