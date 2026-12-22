---
title: Claude Projects（新版）拆解：架构、Remote Control 与实践
description: 新版 Claude Projects 的协调者与 thread 架构、本地 thread 背后的 Remote Control，以及额度、仓库和中转站共存的实践经验。
date: 2026-12-13
cover: ../../../assets/covers/threads.svg
featured: true
---

> 资料来源：Claude Code 官方文档、Claude 帮助中心、官方博客，以及实际使用中的排查与测试。

新版 Projects 目前处于 **public beta**，功能和设置项的位置还在频繁变动，以官网最新文档为准。

---

## 1. 一句话概括

新版 Project = **一个长期运行的云端"协调者"对话** + **它按需启动的一批并行会话（thread）**。所有 thread 通过**项目说明、项目记忆、仓库和文件**共享上下文。你只管往项目对话里丢任务，Claude 负责拆分、分派、跟踪和汇报。

---

## 2. 架构总览

### 2.1 三层结构

![Claude Projects 架构总览](../../../assets/claude-projects/architecture.png)

- **协调者（Project coordinator）**：一个长期运行的会话。它接收你发的每条消息，决定哪些要变成 thread，并跟踪自己开出的所有 thread。它**只看得到 thread 汇报的内容，看不到 thread 中间的每一步**。
- **Thread**：干活的单元。每个 thread 都是一个独立的会话，有自己的上下文窗口，负责一块工作，做完后向项目对话汇报。云端 thread 是一个完整的 Claude Code 云端会话。
- **Overview 面板**：按状态列出所有 thread，可以看到哪些需要你处理。

> 它和 subagent 的区别：subagent 是在**一个会话内部**做旁支任务，做完把摘要交回给那个会话；thread 是由协调者启动的**完整会话**，向项目对话汇报。thread 自己干活时还可以再调用 subagent，所以结构是"协调者 → thread → subagent"三层。

### 2.2 路由规则

你发的每条消息，协调者会这样处理：

- 简单问题：一般直接在对话里回答
- 新任务：开一个新 thread，或者交给已经在做这一块的 thread，并告诉你交给了谁
- 一条消息里有几个互不相关的任务：拆成几个 thread 分别做
- 有时只是提出建议的 thread 列表（Suggested threads），等你确认后再开

**默认开的是云端 thread**。只有在下面两种情况下，才会派成本地 thread：你在 + 菜单里选了 "Work locally" 或 "Work in a local folder"，或者你的消息里明确说了要在你的电脑上做。

这些路由偏好都可以直接用自然语言调整，比如"先列出 thread 等我确认"、"最多同时跑两个"、"这个问题直接在这里回答"。Claude 会把这类偏好存进项目记忆，但它们**只是指令，不是强制设置**，比如线程数上限不是硬性上限。需要确保生效的规则，写进项目说明更可靠。

### 2.3 thread 启动时拿到什么

| | 云端 thread | 本地 thread（Remote Control） |
|---|---|---|
| 项目说明 | 有 | 有 |
| 项目记忆 `MEMORY.md` | 启动时读取索引，需要时再打开其他文件 | **不会预先加载** |
| 代码从哪来 | 从 GitHub 把仓库克隆一份到云端 VM 里 | 直接在你本机的文件夹里读写，不克隆、不上传 |
| 仓库里的 `CLAUDE.md` 和 `.claude/rules/` | 加载 | 按本机 Claude Code 的规则加载 |
| 仓库里的 skills、agents、commands | 加载（少数情况例外） | 本机已有的 |
| 仓库里的 `.mcp.json` | 不加载，改用 claude.ai 账户上的 connectors | 用本机的 MCP |
| `.claude/settings.json` 里的 hooks、权限规则、`env` | 都不生效 | 用本机的配置 |
| 网络、密钥、预装工具 | 由项目的云端环境决定 | 你本机的环境 |
| 权限模式 | 能用 auto mode 时就用 auto mode | 默认 auto mode，可以通过 `--settings` 改 |

以上各项都出自官方文档。

### 2.4 共享上下文的三种载体

| 载体 | 内容 | 怎么设置 |
|---|---|---|
| **项目说明** | 发给每个新 thread 和协调者的固定要求，最多 16,000 字符 | 项目设置 → General → Project instructions，或者直接让 Claude 改 |
| **项目记忆** | Claude 自己维护的笔记（需求、决策、踩过的坑），以文件形式保存，索引是 `MEMORY.md` | 在对话或任何云端 thread 里说"记住……"或"忘掉……"；在项目设置 → Memory 里可以查看和删除 |
| **仓库、文件和环境** | 云端 thread 要克隆的仓库、`/mnt/project-files` 下的文件、云端环境 | 项目设置 → Environment，或者在 Context 页签里添加 |

协调者本身也不会一直带着全部历史，而是靠最近的消息、最近的 thread 和项目记忆来工作。所以**重要的约定要写进项目说明或项目记忆**。项目设置里对说明、仓库、环境的修改，**只影响之后新开的 thread**。

### 2.5 为什么协调者放在云端

官方文档没有专门解释这个设计，只描述了它带来的能力。根据这些能力，大致可以归纳出以下几点：

| 原因 | 说明 |
|---|---|
| **任何设备都能操作** | 手机、网页、桌面端连的是同一个云端协调者，项目状态只有一份，不会出现"电脑上派的任务手机上看不到"的情况 |
| **你不在，工作也继续** | 协调者如果跑在你电脑上，合盖、关机、断网它就停了。放在云端，云端 thread 可以通宵跑，协调者也能一直接收汇报、推进下一步 |
| **它要调度云端 thread** | 大部分 thread 跑在 Anthropic 的云端 VM 里，调度者和被调度者在同一侧，开 thread、收汇报、管理状态都最直接 |
| **要能接收外部事件** | auto-fix 依赖 GitHub 的 webhook（CI 失败、新的 review 评论），需要一个一直在线、能被访问到的地址；你的笔记本在 NAT 后面、经常离线，接不住这些事件。定时任务也一样，需要到点时有东西在线去触发 |
| **状态集中，不依赖设备** | 项目说明、项目记忆、thread 列表和状态都保存在云端，换设备、重装电脑都不会丢，任何一端看到的都是同一份 |

**代价**：凡是要用你电脑的任务，就只能反过来，由你的电脑主动连出去领任务，这就是 Remote Control 存在的原因（见第 4 节）。另外，项目只能用官方套餐的额度，没法走中转站或网关。

---

## 3. 云端 thread 的生命周期

![云端 thread 生命周期](../../../assets/claude-projects/thread-lifecycle.png)

### 3.1 Overview 里的 thread 状态

| 状态 | 含义 |
|---|---|
| Ready for review | PR 已开，等你审 |
| Waiting on you | 需要你回复或审批，或者已经失败 |
| Working | 正在运行 |
| Landing | PR 在合并队列里，或已批准并开了 auto-merge |
| Idle | 做完了，没有在等任何东西 |
| Resolved | 已结束：你手动标记、你完成了最后一步（比如合并）后由 Claude 标记，或者一周没有活动后自动标记。可以重新打开 |

### 3.2 关键机制

- **准备阶段**：thread 第一次启动时要先准备好云端环境，所以第一条更新会慢一点。setup script 大约 5 分钟内跑完才会被缓存。GitHub 凭证不会进入 VM，克隆和推送由服务端的 GitHub 代理加上凭证。
- **分支和 PR**：默认从仓库的默认分支切出新分支。你要求时才开 PR；如果是 bug 修复这类明确的改动，也可能自己开。基准分支、命名规则、什么时候开 PR，都可以写进项目说明。
- **auto-fix**：PR 开出来以后，**不管你其他云端会话有没有开 auto-fix**，项目 thread 都会开着它盯这个 PR：CI 失败就修复推送，有 review 评论就处理，检查通过后在 thread 里通知你。
  - 处理策略：修法明确就直接改；评论有歧义或涉及架构层面，先问你；重复事件只记一笔
  - 回复 review 评论用的是**你的 GitHub 账户**，但会标注出自 Claude Code。如果仓库里有被评论触发的自动化（比如 Atlantis、监听 `issue_comment` 的 Actions），要特别小心
  - **盲区**：基础分支往前推进、产生合并冲突时，GitHub 不发 webhook，auto-fix 察觉不到。需要你进 thread 让它 rebase
- **审批**：审批提示只出现在那个 thread 里面。你在项目对话里说"继续"，它不会动。
- **沙箱暂停**：每轮对话之间沙箱会暂停。如果恢复不了，thread 会从一份新克隆接着做，**没提交的改动会丢**。长任务要让它勤提交、勤推送。
- **上下文**：thread 会自动压缩上下文；真的满了会提示 "ran out of context"，有时会自动换到新会话里接着做。
- **删除**：删除 thread 或整个项目，不会影响已经推到 GitHub 的分支和 PR。

### 3.3 代码会不会过时

云端 thread **不会在每次操作前检查 GitHub 上的代码有没有变化**。

| 时机 | 拿到的代码 |
|---|---|
| **新开 thread** | 启动时克隆仓库，从默认分支的最新提交切出新分支，是**开 thread 那一刻的最新代码** |
| **同一个 thread 继续干活**（追问、被唤醒） | 沙箱在轮次之间只是暂停，恢复后还是原来那份文件，**不会自动拉取**默认分支上的新提交 |
| **沙箱恢复失败** | 从一份新克隆接着做，没提交的改动会丢 |

基础分支前进、产生合并冲突时，GitHub 不发 webhook，auto-fix 也察觉不到。所以一个开了很久的 thread，可能还在旧代码上分析和修改：比如这期间别的 thread 的 PR 已经合进主分支，或者你自己推了改动。结果可能是结论过时，或者到合并时才发现冲突。

避免的办法：

1. **新工作开新 thread**：新 thread 天然从最新的默认分支开始。官方也建议，闲置超过 prompt 缓存有效期的 thread，新工作交给新 thread 做，还更省额度。
2. **在项目说明里要求先同步**（这是指令，不是平台机制）：
   ```text
   开始修改前、以及开 PR 前，先 git fetch，并把分支 rebase 到最新的默认分支；有冲突先告诉我。
   ```
3. **长时间运行的 thread 手动提醒**：主分支有重要更新后，进那个 thread 说一句"先 rebase 到最新主分支"。

本地 thread 没有这个问题：它直接在你电脑的文件夹里读写，看到的永远是文件夹当前的状态。要注意的是另一件事：你和本地 thread 同时改同一个文件夹，两边可能互相覆盖，可以用 worktree 模式隔离，或者错开时间。

---

## 4. 本地 thread 与 Remote Control

### 4.1 Remote Control 是什么

Remote Control 的字面意思是：**从远处操控你电脑上的 Claude Code 会话**。

- **最早的用途**和项目无关：你在电脑上开了一个 Claude Code 会话，出门后在手机或网页上接着操作它。这里的"远处"指的是你自己，在另一台设备上。
- **在项目里多了一个用法**：由**云端的协调者**通过这条通道，让你的电脑开一个本地 thread。之后你在任何设备上都能看进度、追问、审批，本地 thread 做完也通过它把结果汇报回协调者。

> 常见误解：Remote Control **不是"云端 thread 控制本地 thread"**。thread 之间不直接通信，云端 thread 也不会去控制本地 thread。准确的说法是：Remote Control 让**你（任何设备）和云端协调者**，通过一条从你电脑主动连出去的通道，操控**你电脑上的 Claude Code 会话**。真正干活的始终是你电脑上的那个会话，远端只负责下达指令、查看结果。

### 4.2 为什么需要 Remote Control

**核心原因：协调者在云端，而你的电脑在 NAT 和防火墙后面，云端没法直接连进来。** 本地任务又必须真的在你电脑上执行，因为要用到本机的文件、数据库、模拟器、VPN 后面的 API、本机装的 MCP 和 hooks。所以需要一条**从你电脑主动连出去**的通道：命令和文件操作在本机执行，控制和消息走云端。Remote Control 就是现成的这条通道。

> 常见误解：你坐在 Mac 前面，用桌面端和项目对话，本地 thread **也一样要走 Remote Control**。项目对话和协调者始终跑在云端，桌面端只是在给它发消息。

### 4.3 工作原理

![本地 thread 的工作原理（Remote Control）](../../../assets/claude-projects/remote-control-flow.png)

官方说明的连接机制：本地会话**只发出站 HTTPS 请求，从不在本机开放入站端口**；启动时向 Anthropic API 注册并轮询任务；所有流量都走 TLS，使用多个各自独立过期的短期凭证。拆开来看：

| 机制 | 含义 | 类比 |
|---|---|---|
| **只发出站请求，不开入站端口** | 入站是外面的机器主动连进你的电脑，需要开一个端口等着；出站是你的电脑主动去连外面的服务器。Remote Control 只走出站，外面的机器没法直接连进你的电脑，所以不用配端口映射、不用改防火墙，在公司内网、家里路由器后面都能用 | 你自己出门取快递，而不是在家门口开个门让谁都能敲 |
| **注册 + 轮询** | 启动时先向 Anthropic 的服务器报到（"我是某账户的这台电脑，在线了"），之后隔一段时间就问一次"有没有给我的任务"，有就领回来在本机执行 | 每隔一会儿去快递柜看一眼，而不是让快递员直接进你家 |
| **TLS + 多个短期凭证** | TLS 是 HTTPS 那层加密，传输过程中别人看不到内容；证明身份的令牌有好几个，各自独立、很快过期，就算某个被偷，能用的时间短、影响范围也有限 | 一次性门禁卡，而且好几张分开管 |

### 4.4 两种连接方式

| 方式 | 怎么做 | 用哪个账户 | 说明 |
|---|---|---|---|
| 桌面端开关 | Settings → Code → 打开 **Let your phone and claude.ai start sessions here**，并把文件夹加进下面的列表 | 桌面端登录的账户 | 桌面端开着时就能跑 thread |
| 终端 | 在文件夹里运行 `claude remote-control` 并保持运行，git 仓库可以加 `--spawn worktree` | CLI 登录的账户 | 每个 thread 可以有自己的 worktree |

两种方式都需要 Claude Code **v2.1.302 或更高版本**。Team 和 Enterprise 需要 Owner 先在组织层面开启 Remote Control。

### 4.5 前提条件与限制

- **认证**：只支持 claude.ai 订阅登录（Pro、Max、Ultra、Team、Enterprise），**不支持 API key**
- **接口地址**：使用 Bedrock、Google Cloud Agent Platform、Microsoft Foundry，或者 `ANTHROPIC_BASE_URL` 指向 `api.anthropic.com` 以外的地址（网关、中转站）时，**不可用**
- **环境变量**：设置了 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 或 `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` 时，**不可用**
- **在线要求**：电脑要醒着，进程要在跑。电脑睡眠时本地 thread 暂停，桌面端或 `claude remote-control` 退出时停止。桌面端可以打开 **Keep this computer awake for Remote Control**
- **断网**：server 模式下断网大约 10 分钟后，进程会退出
- **可信设备**（可选开启）：设备要先注册，登录超过 18 小时要用 Face ID、Touch ID、Windows Hello 或 passkey 确认一下
- **账户归属**：会话只会出现在发起连接的那个账户下，所以发起连接的那一端必须和项目是同一个账户
- **并发**：两个 thread 同时在同一个文件夹里干活，会互相覆盖改动。git 仓库建议用 worktree 模式

### 4.6 数据去向：目录会不会被拷到云端？

| 方式 | 会不会拷贝 |
|---|---|
| 上传到项目 Context | **会**，上传的是副本；隐藏文件和 `node_modules` 不上传；本地改了要重新上传 |
| 本地 thread 用的文件夹 | **不会整体上传**，执行和文件访问都留在本机 |

但要注意：Remote Control 连接期间，**会话记录（你的消息、Claude 的回复、工具调用记录）会存到 Anthropic 的服务器上**。Claude 读过的文件内容、命令输出，会作为上下文发给模型，也会出现在会话记录里。所以准确的说法是：**目录不会被打包上传，但 Claude 实际读过的那部分内容会进入云端。**

防护建议：在本机 `~/.claude/settings.json` 里加 deny 规则，本地 thread 会遵守本机的权限设置。

```json
"permissions": { "deny": ["Read(**/.env)", "Read(**/.env.*)"] }
```

### 4.7 典型场景：手机下发任务，电脑在本地执行

手机上发任务 → 云端协调者路由 → 你电脑上的桌面端轮询到任务 → 在本地文件夹里执行 → 结果汇报回来。在手机上还能打开 thread 看进度、追加指令、回答审批。

前提是电脑醒着，桌面端开着并打开了上面的开关，文件夹已经加进免询问列表（不然每次都要点授权卡片）。

### 4.8 和其他工具的手机端控制对比（Alma、T3 Code）

思路的根子是一样的：电脑都在 NAT 后面，所以都由**电脑主动连出去**，手机再通过一个中间节点找到它。区别在于中间那个节点的角色。

- **Alma：纯中继**。桌面端主动向外连到 relay 并保持连接；手机把请求发给 relay，relay 沿着这条连接转给桌面端（HTTP、SSE、WebSocket 都能走）。端到端加密默认开启，relay 只能看到密文。有官方托管的 relay（relay.alma.now），也可以用 Docker 或 Cloudflare Workers 自建；手机和电脑在同一局域网时会自动切到内网直连。
- **T3 Code：多条路线，谁先通走谁**。一台机器可以同时有局域网、Tailscale、其他 VPN、公网 URL、SSH、T3 Connect 几条路线，用最先响应的那条。T3 Connect 是它的中继方案：装一个托管的 relay 客户端，建立通往 T3 Relay 的隧道。官方更推荐 Tailscale。
- **Claude Remote Control：云端是"大脑"，电脑是"工人"**。本地会话向 Anthropic API 注册后轮询领任务，这一步思路相同；但中间这一层不只是转发。

| | Alma / T3 Code | Claude Remote Control |
|---|---|---|
| 中间层的角色 | **哑管道**，只转发数据 | **有状态的服务**：存会话记录、管理会话、分派任务 |
| 数据以谁为准 | 你的电脑，桌面端就是服务器 | 云端：会话记录存在 Anthropic 服务器上，各端同步 |
| 加密 | 端到端，中继看不到内容 | TLS 传输加密；会话记录 Anthropic 能看到（模型本来也要看） |
| 谁能下指令 | 只有你（手机或网页） | 你，**还有云端协调者**（项目的本地 thread 就是这么派下来的） |
| 能否自建中继 | 能 | 不能，只能用 Anthropic 的 |
| 能控制哪些 agent | 多种：Claude Code、Codex 等 | 只有 Claude Code，只能用官方账号 |

**为什么 Claude 要这么设计**：如果中间层只是哑管道，就做不了 Projects。协调者需要读写会话、给你的电脑派任务、在你手机离线时也继续推进，这些都要求中间层是一个有状态、一直在线的服务。代价是隐私模型不同：Alma 和 T3 走中继时内容对中继不可见，而 Claude 的会话记录会存在 Anthropic 那边。

OpenAI 的 Codex 也有类似功能：在 Codex App 所在的主机上开启远程访问，用 ChatGPT 手机 App 扫码后控制这台主机。

一句话总结：**三家都是"电脑主动外连 + 中间节点转发"。Alma 和 T3 的中间节点是透明的管道，Claude 的中间节点是有状态的云端服务**，所以才能在上面叠加协调者和多 thread 调度。

---

## 5. 优点与局限

### 5.1 优点

| 优点 | 说明 |
|---|---|
| **一个入口，自动并行** | 不用自己拆任务、开会话、拼结果。下达一次指令，Claude 负责拆分、分派、跟踪 |
| **上下文只设一次** | 项目说明和项目记忆自动传给每个新 thread |
| **离开电脑也照样干活** | 云端 thread 关掉电脑也会继续，回来在 Overview 里看结果 |
| **随时随地操控** | 手机、网页、桌面端都能下达任务、看进度、做审批 |
| **完整的代码协作流程** | 分支、PR、auto-fix、合并队列都会自动跟进 |
| **云端和本地混合** | 大部分任务在云端跑，需要本机环境的任务派到本地 |
| **Remote Control 的连接方式较安全** | 只有出站连接，不开端口，凭证短期有效，可以开启可信设备校验 |
| **协调者上下文很干净** | 它只接收汇报，看不到 thread 的每一步，因此不容易被细节撑满上下文 |

### 5.2 局限与代价

| 局限 | 说明 |
|---|---|
| **额度消耗快** | 每个 thread 都是一个完整的会话，协调者本身也要花 token，Idle 的 thread 被唤醒也会消耗额度；Pro 套餐尤其明显 |
| **只能用官方额度** | 不能走中转站、网关或 API key。云端部分跑在 Anthropic 云上，Remote Control 要求请求直接发到 `api.anthropic.com` |
| **只支持 GitHub** | 只支持 github.com，不支持 GitHub Enterprise Server、GitLab、Bitbucket |
| **CLI 不能直接用** | 项目只能在网页、桌面端、手机上用，终端 CLI、VS Code、JetBrains 都不支持 |
| **不能共享** | 一个项目只属于一个用户；thread 也不能在项目之间移动 |
| **路由靠指令** | 协调者偶尔会派错（比如该在本地做的被派到了云端），线程数限制也不是硬性的 |
| **本地 thread 依赖电脑在线** | 电脑睡眠就暂停，进程退出就停止 |
| **云端和本地的配置不对称** | 云端 thread 不用仓库里 `settings.json` 的 hooks、权限和 env；本地 thread 不加载项目记忆 |
| **thread 之间不直接通信** | 云端 thread 缺代码时，不会自动转交给本地 thread |

---

## 6. 额度与模型

### 6.1 额度是共用的

云端 thread、协调者、本地 thread，和你 claude.ai 的聊天、其他用官方账号的 Claude Code 会话，**全部共用同一个套餐额度**。云端 VM 本身不额外收费。

- 碰到 5 小时限额或每周限额，thread 和协调者都会停下来等待，**默认在限额重置后自动继续**。不想这样，可以在项目设置 → General 里关掉 "Continue threads automatically when usage limits reset"
- 需要更多额度，可以加购 usage credits
- 项目设置 → Usage 里能看到每个 thread 用了多少 token

### 6.2 模型设置

| 设置对象 | 在哪设置 |
|---|---|
| 协调者 | 项目设置 → General → **Coordinator** |
| 新开 thread 的默认值（模型和 effort） | 项目设置 → General → **Threads** |
| 单个任务 | 在任务里直接说，比如"这个任务用小一点的模型" |
| 正在跑的 thread | 打开那个 thread，用它自己的模型选择器 |

选了套餐不包含的模型或上下文长度，会提示 "Additional usage credits are required"。

### 6.3 省额度的办法

- 协调者用中等模型；日常 thread 用中等模型 + 中等 effort；复杂任务在任务里单独指定大模型
- 让协调者限制并发数，小问题直接在对话里回答
- 超过 prompt 缓存有效期的闲置 thread，不要再给它追加任务，新开一个更省
- PR 合并后，让 thread 停止盯 PR，免得被 CI 或评论反复唤醒

---

## 7. 怎么把代码和文件交给项目

### 7.1 选择方式

| 需求 | 推荐方式 |
|---|---|
| 只是读和分析资料（文档、日志、导出数据） | **上传到 Context**，交给云端 thread |
| 代码在 GitHub 上 | **把仓库加进项目**，云端 thread 在分支上改，最后开 PR |
| 代码只在本地，或者托管在 GitLab、公司内部仓库等非 github.com 平台 | **本地 thread** |
| 要在本机跑起来（本地数据库、模拟器、VPN 后面的服务） | **本地 thread** |
| 要原地修改本机文件 | **本地 thread** |
| 文件太大或太敏感 | **本地 thread** |

一个项目里可以混用：大部分任务交给云端，个别需要本机的任务派到本地。

还有一个相关的功能：云端会话可以通过桌面端连接你电脑上的某个文件夹（比如调用 Mac 上的 Xcode 编译），但**只适用于你自己开的会话，不适用于项目 thread**。

### 7.2 支持哪些代码仓库

两种 thread 对仓库的要求完全不一样：

| | 云端 thread | 本地 thread |
|---|---|---|
| 支持的仓库 | **只支持 github.com**（私有仓库可以） | **任何 git 仓库都可以** |
| 不支持的 | GitHub Enterprise Server、GitLab（包括 gitlab.com 和自建）、Bitbucket、公司内部自建的仓库 | 没有限制 |
| 原因 | 云端 VM 要通过 Claude GitHub App 和 Anthropic 的 GitHub 代理去克隆、推送代码 | 用的就是你本机的 git、凭证和网络 |

- **只在本地 thread 里用的话，内部仓库完全没问题**：本地 thread 在你电脑上跑的 `git pull`、`git push`，和你自己在终端里敲的命令一样，用的是本机配置的远程地址、SSH key 或 token，也走你本机的网络（包括公司 VPN）。不管是自建 GitLab、Gerrit 还是其他内网仓库，你平时能推，它就能推。
- **想用云端 thread 的话，内部仓库就不行**：它只能访问 github.com，也连不进你的内网。真想用，只能把仓库镜像一份到 github.com，但这对公司内部代码通常不合规，要先确认公司的规定。
- **本机代码不会被自动传到 GitHub**：本地 thread 只有在你让它执行 `git push` 这类操作时，才会推到你仓库配置的远程地址。

---

## 8. 实践案例：中转站和官方账号共存（ais-switch）

### 8.1 背景

- 桌面端登录的是**官方账号**
- CLI 和 T3 通过 **ais-switch**（cc-switch 的一个分支）走中转站或公司网关
- 症状：在项目里派本地 thread 时，报 Remote Control 错误

### 8.2 根因

ais-switch 默认把供应商配置写进 `~/.claude/settings.json` 的 `env` 里：

- `ANTHROPIC_BASE_URL=http://127.0.0.1:8317`，加上 `ANTHROPIC_AUTH_TOKEN`
- 通用配置里还有 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`

桌面端本地会话也会读 `~/.claude/settings.json`。官方文档说明：桌面端用 Claude 账号登录时，会**强制把 `ANTHROPIC_BASE_URL` 设成 Anthropic 官方地址**，而 settings.json 里和桌面端已设置变量同名的值会被忽略。但 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 不在桌面端覆盖的范围内，它会**直接让 Remote Control 不可用**。中转站的 token 也可能漏进来。

所以整个过程是：协调者（云端）→ 通过 Remote Control 让本机开 thread → 本机的 Claude Code 读到了这些配置 → Remote Control 被禁用 → 报错。

### 8.3 方案：把 ais-switch 的配置目录隔离出去

| 步骤 | 操作 |
|---|---|
| 1 | 在 `~/.ais-switch/settings.json` 里加上 `"claudeConfigDir": "/Users/<用户名>/.claude-relay"`（先备份） |
| 2 | 建好 `~/.claude-relay`，把 `CLAUDE.md`、skills、agents、commands 拷过去 |
| 3 | 在 `.zshrc` 里加一个函数，只影响终端：`claude() { CLAUDE_CONFIG_DIR="$HOME/.claude-relay" command claude "$@"; }`，**不要用 export**（桌面端在 macOS 上会读 shell 配置文件里导出的变量） |
| 4 | 清理 `~/.claude/settings.json` 里的 `ANTHROPIC_*` 和 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` |
| 5 | 在 ais-switch 里先切到别的供应商，再切回来，让它把配置写进新目录；然后重启 ais-switch 和桌面端 |
| 6 | T3 这类直接调用 `claude` 程序、不经过 shell 的工具：在它自己的设置里把 `CLAUDE_CONFIG_DIR` 填成**绝对路径** `/Users/<用户名>/.claude-relay` |

### 8.4 验证结果

| 检查项 | 结果 |
|---|---|
| `~/.claude/settings.json` | 已经没有中转站相关的配置 |
| `~/.claude-relay/settings.json` | ais-switch 已经写进来，地址是 ais 的本地代理 `127.0.0.1:15721` |
| `claude doctor`（终端） | 显示自定义的 `ANTHROPIC_BASE_URL`；Remote Control 不可用，这是预期的 |
| ais-switch 代理日志 | 18:14:23 有一条 `proxy` 请求，上游是公司网关，状态 200，和终端发请求的时间对得上 |
| 项目本地 thread | 正常运行，头部有电脑图标，报告的 `ANTHROPIC_BASE_URL` 是 `https://api.anthropic.com`，由桌面端注入 |

### 8.5 最终状态

| | 配置目录 | 走哪里 |
|---|---|---|
| 桌面端，以及项目的本地 thread | `~/.claude` | 官方账号，`api.anthropic.com` |
| 终端 CLI、T3 | `~/.claude-relay` | ais 代理（`127.0.0.1:15721`）→ 当前选中的供应商 |
| 项目的云端 thread | 不涉及本机配置 | 官方账号 |

### 8.6 踩过的坑

- **全角 `～`**：T3 里填了 `～/.claude-relay`，结果路径被拼成了 `/Users/<用户名>/～/.claude-relay`，报未认证。路径一律用绝对路径
- **切供应商时停错了**：切回来以后实际停在了公司网关上，不是原来的 default。切完要看一眼当前选中的是哪个
- **ais-switch 升级或重置后**：要检查 `claudeConfigDir` 还在不在。检查方法：`grep BASE_URL ~/.claude/settings.json` 应该没有任何输出
- **终端里想用官方账号时**：用 `command claude` 绕过那个函数

---

## 9. 使用建议

### 9.1 项目说明模板（以一个托管在 GitLab 的项目为例）

```text
本项目负责 my-service 的开发与维护。

路由
- 代码仓库在 GitLab，云端 thread 无法访问。
- 凡是需要读写 ~/workspace/my-service 代码、运行测试或脚本的任务，一律作为本地 thread（Work locally）运行。
- 调研、写文档、分析我上传的文件这类不碰代码的任务，可以用云端 thread。

工作方式
- 完成前运行 scripts/run_local_test.sh，并在最终汇报里贴出结果摘要。
- 缺少任何依赖（仓库、密钥、服务、connector）时，在第一条消息里说清楚缺什么，然后停下；不要替代、不要 mock、不要猜。
- 不要读取 .env 和任何密钥文件。
- 合并、force-push、改 CI 配置前必须先问我。
```

### 9.2 上手顺序（来自官方的 "Your first batch" 建议）

1. 先写好项目说明
2. 先派一个小任务，看它怎么汇报、在分支上做了什么
3. 检查 thread 默认用的模型和 effort
4. 先让 Claude "列出 thread 等我确认"、"每次只跑少量"，几个 thread 结果都符合预期后，再放开这些限制

### 9.3 少点 "Work in a local folder" 菜单的办法

1. 在项目说明里写清楚路由规则（推荐）
2. 跟协调者说一次"记住：代码任务一律在本地做"，它会存进项目记忆
3. 在项目设置 → Environment 里，把文件夹加进 **Folders Claude can use without asking**
4. 同一块工作的后续追问，直接在那个本地 thread 的输入框里发

刚开始几个任务，看一眼新 thread 头部有没有电脑图标，就知道派对了没有。

---

## 10. 常见问题

**Q：新版项目会自动把任务交给 subagent 吗？**
A：会自动派活，但派出去的是 **thread（完整的独立会话）**，不是 subagent。thread 内部还可以再调用 subagent。

**Q：为什么本地 thread 一定要 Remote Control？**
A：协调者在云端，必须有一条从你电脑主动连出去的通道，才能把任务下发到本机执行。不管你是在手机上还是在 Mac 上发的任务，都一样。

**Q：如果桌面端和 CLI 登录的是不同的账户，会报错吗？**
A：只有**发起连接的那一端**需要和项目是同一个账户。用桌面端开关连接，就只看桌面端的账户；用 `claude remote-control` 连接，就看 CLI 的账户。

**Q：处理本地文件都需要本地 thread 吗？**
A：不一定。只是读和分析的话，上传到 Context 交给云端 thread 就行。要原地修改、要用本机环境、要在本机跑起来，才需要本地 thread。

**Q：云端 thread 缺代码时，会自动转交给本地 thread 吗？**
A：不会。thread 之间不直接通信。云端 thread 会在汇报里说明缺什么，然后由协调者（或你）决定是否改成本地任务。

**Q：桌面端开的 thread 能用 CLI 的额度（中转站）吗？**
A：不能。项目只能用官方套餐的额度。

**Q：能在 CLI 里用 Projects 吗？**
A：不能直接用。但 CLI（需要用官方账号）可以：①运行 `claude remote-control`，充当本地 thread 的执行端；②运行 `/remote-control`，再在网页上选 "Continue in project"，把会话的工作接进项目（这个选项只在 Pro、Max、Ultra 上有；Team 和 Enterprise 要自己在项目里描述工作，或者推送分支后告诉 Claude）；③用 `--teleport` 把某个 thread 拉到本地，或者用 `-p --cloud <id>` 给它发消息（未验证）。

**Q：项目能设置模型吗？**
A：可以，协调者和 thread 分开设置，单个任务、单个 thread 也能单独改，见第 6.2 节。

---

## 11. 参考资料

- [Projects redesigned: from folder to conversation](https://claude.com/blog/projects-redesigned)：官方博客，发布公告
- [Let Claude coordinate ongoing work with Projects](https://code.claude.com/docs/en/claude-projects)：**核心文档**
- [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)：云端会话、auto-fix
- [Continue local sessions from any device with Remote Control](https://code.claude.com/docs/en/remote-control)：Remote Control
- [Claude Code Desktop](https://code.claude.com/docs/en/desktop)：桌面端的环境变量和配置规则
- [Configure cloud environments](https://code.claude.com/docs/en/cloud-environments)：云端环境的网络、密钥、setup script
- [Automate work with scheduled tasks](https://code.claude.com/docs/en/routines)：定时任务
- [Run agents in parallel](https://code.claude.com/docs/en/agents)：几种并行方式的对比
- [Alma Relay（GitHub）](https://github.com/yetone/alma-relay)：Alma 中继的工作方式与自建
- [T3 Code 文档](https://raw.githubusercontent.com/pingdotgg/t3code/main/docs/README.md)：含 Remote access 说明
- [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects)：帮助中心说明（新版的可用套餐与迁移）
