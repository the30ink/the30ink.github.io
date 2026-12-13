---
title: 用 Astro Starlight 搭这个站
description: 为什么把公开的文章从笔记库里分出来，以及这个站是怎么搭起来的。
date: 2026-12-13
---

## 起因

之前所有东西都放在 Obsidian 里。写的时候很顺手，但过一阵想回头看，或者想发给别人看，就不太方便：笔记库只有在 Obsidian 里打开才好读，里面还混着不能公开的内容。

所以拆成了两部分：

- **笔记库**：所有资料、草稿、私人内容，放在 iCloud 里同步，不进 git。
- **这个站**：单独的 GitHub 仓库，只放整理好、愿意公开的文章。

两边不互相链接。一篇笔记整理好了，就复制一份到这里发布，之后以这里的版本为准。

## 选型

静态站生成器选了 [Starlight](https://starlight.astro.build/)，它是 Astro 官方的文档主题：

- 写普通 Markdown，左侧目录按文件夹自动生成；
- 自带全文搜索，不依赖第三方服务；
- 生成纯静态页面，可以放在 GitHub Pages 上。

## 发布流程

```bash
# 在 src/content/docs/ 对应栏目下新建一篇 .md
git add . && git commit -m "add: 新文章"
git push
```

推送后 GitHub Actions 会自动构建并部署，一两分钟后网页就更新了。

## 外观

- 标题用 [霞鹜文楷](https://github.com/lxgw/LxgwWenKai)，正文用系统字体，保证阅读清楚；
- 只用一个强调色：石青；
- 支持深色模式，跟随系统设置。
