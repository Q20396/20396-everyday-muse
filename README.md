# 20396 Everyday Muse · 日常版

**In one line:** a judgment layer for your Muse — conclusion first, one clear pick, every claim checked against its source before it is reported. It does not add new tools; it makes the tools Muse already has behave like a careful chief of staff: morning email digests without the promos, price checks at the checkout total, loyalty benefits matched before you travel, and nothing sent, paid or published without your explicit go-ahead.

**Install in one sentence** — paste this to your Muse:

> 请从 https://github.com/Q20396/20396-everyday-muse 的最新正式 Release 安装 `muse_cli_direct` 技能到 `~/workspace/custom-skills/muse_cli_direct/`，装完按 SKILL.md「首次安装验证」自检并报告结果。

当前正式版本：v0.6.0（2026-12-22）——变更见 CHANGELOG.md。工程任务用搭档技能 [20396 Code Muse](https://github.com/Q20396/20396-code-muse)。

## 30 秒演示

一支 Three.js 3D 版 30 秒演示：黑色毛绒 Muse 住进一间简约工业风小房间（灰砖墙、书桌电脑、沙发、书架、落地灯、床、安检门），30 秒自动演完六幕，中英文可切换、带声音，镜头自动环绕推近，也可拖动旋转、双指/滚轮缩放，停手几秒自动回到自动镜头：

1. **痛点**（0:00）——书桌前手忙脚乱，行程、天气、权益卡片乱飞，没人帮你盯
2. **早报三版本 + 天气五色预警**（0:04）——沙发上看早报，ADHD（默认）/ ASD / 读写障碍三版自己选；五色天气灯亮起 🟢正常 🔵一般 🟡注意 🟠改行程 🔴极端，超级厄尔尼诺重点看高温与暴雨，出发前 3 天、1 天复查
3. **行程抓取 + 权益建档**（0:10）——行程卡片飞进档案柜、小飞机划过；读邮件抓机票酒店建行程，会员等级、信用卡、Priority Pass (PP) 卡一次报齐建档，信用卡权益先问权限再抓官方条款存档
4. **买前权益最大化**（0:16）——3D 价格柱比价、金币掉落；订票酒店租车前交叉对比到手价、会员价、信用卡权益和租车保险，一句结论告诉你刷哪张卡、走哪个渠道
5. **安装前门禁**（0:21）——安检门扫描 skill 盒子，出 ✓ PASS；装任何 skill、跑外部命令先隔离扫描危险模式，出报告、你点头才放行
6. **一句话安装**（0:26）——熄灯上床睡觉冒 Zzz、金星升起；把上面那句安装话术发给你的 Muse 就行

Muse 的技能不是软件，只是一份给 AI 读的 Markdown 说明书。装技能就是复制文件夹，不用装别人写的包，Muse 直接调命令行，一样能做，还少一层风险。

这份 skill 整理了日常功能，全部用 Muse 已连接的命令行工具直接做。核心文件只保留触发条件、判断标准和证据要求，不重复 Muse 自带技能的操作教程：

1. 重要邮件检查：查 Gmail 和 Hotmail 当天新邮件，跳过促销，只留要回的
2. 每周复盘：列本周待办、截止日、等回音的线程，逐项核对最新状态
3. 对外分享先脱敏：发前搜一遍身份证号、电话、地址、卡号，有就删
4. 发货 / 交付前核验：按清单逐项对，不凭记忆说“发了”
5. 财务对账：发票、收据、银行流水三方对上，差额标出来
6. 历史价检查：查历史价、现价和到手总价，判断是不是高点
7. 记忆整理：删过期、冲突、重复的旧记录，只留还有效的
8. 发布前核实：每个说法回原出处核对一次，没来源就不写
9. 对话状态检测：说「状态检测」，查真实上下文占用加错误证据，只给三档结论，不打分
10. 年终复盘与明年押注：先拉证据再反思，目标筛到最多 5 个核心，维护与搁置分开
11. 会员权益自动匹配：出行前核里程、休息室、酒店权益，经同意登录官网同口径对比第三方
12. 可选 Gemini 外援：没 API 或不想充值直接忽略，有条件时当第二意见

## 真实使用案例（功能示例）

- **早报**：每天早上查两个邮箱，跳过促销，只报要回的邮件和临近截止日；没有新邮件就不打扰。
- **买东西定一只**：逐件核规格、适配和到手总价，给单一首选并写明哪些不买、价格到多少就换一只。
- **出行前对权益**：核里程、休息室、酒店会员权益，去机场酒店前主动提醒能用什么。
- **对外分享先脱敏**：转发文件前搜一遍身份证号、电话、地址、卡号，有就删掉再发。
- **状态检测**：说一句「状态检测」，查真实上下文占用和错误证据，只给三档结论，不打智力分。
- **对比出图**：对比任何东西默认出条状图，名字直接写在条上，不用对着图例猜。

## 安装

从本仓库的最新正式 Release（当前 v0.6.0）下载 `muse_cli_direct` 文件夹里的 `SKILL.md`、`skill.yaml` 和 `references/external-skills.md`，保存到自己的自定义技能目录 `~/workspace/custom-skills/muse_cli_direct/`（references 子目录一并保留）。不要用预发布或草稿版。

装完按 `SKILL.md` 里「首次安装验证」一节自检，全部通过才算装好。

## 装完先改这几处

技能里有些值是按作者自己的情况写的示例，装完先按自己情况改：

- 邮箱账号：把示例里的 Gmail / Hotmail 账号换成自己的，查不到的邮箱就删掉对应那条。
- 巡查节律和简报窗口：示例是每 10 分钟巡查、只在当地 09:00–21:30 发简报，按自己习惯改。
- 水位文件：去重用的水位文件路径按自己工作区改。
- 每两周任务：想收到升级提醒，在 Muse 里另行设置每两周任务；只更新 Skill 文件不会自动创建每两周任务。

## 在 Meta Muse 中使用

技能目录包含 `SKILL.md` 和 `skill.yaml`。在已有该目录的 Muse 工作区中，可以说：「请读取并按 `muse_cli_direct` 处理。」

在一个 Muse 工作区中已确认手动读取新版，并用虚构资料验证邮件筛选、脱敏副本和记忆待处理清单。v0.1.1 起安装步骤已按「首次安装验证」写清；自动加载及真实连接器尚未验证。

## 每两周检查升级

如需提醒，可在 Muse 里设置每两周任务：「每两周按 `muse_cli_direct` 检查 GitHub 正式版本。只在发现新版时问我是否升级。」每两周检查读最新正式 Release 的标签和 changelog，与本地 `skill.yaml` 里的 `version` 字段比对。手动导入时请记下对应的 Release 标签，便于比较。仅更新 Skill 文件不会创建每两周任务。自动调度及提醒尚未实测。

## 怎么收到新版提醒

GitHub 不知道谁下载了附件，没法主动推送；想收到新版提醒，用下面两个办法：

- 仓库 Watch：打开本仓库页面，点右上角 Watch，选 Custom，只勾 Releases；有新正式版发布时 GitHub 会发邮件通知。也可以订阅发布动态：https://github.com/Q20396/20396-everyday-muse/releases.atom
- 每两周检查：在 Muse 里设每两周任务（见上一节），每两周读一次官方仓库的正式 Release，对比本地 `skill.yaml` 的版本，有新版只提醒一次。注意：只更新 Skill 文件不会自动创建每两周任务，得自己设。

## 避坑

- 带 `--dangerously-skip-permissions` 的别装
- 满篇邀请码、推广链接的别装
- 教导出登录 Cookie、自动对外发消息的别装

一句话总结：技能包省的是写提示词的功夫，不是能力。能力本来就在命令行里，不用装，也能用。

如果这个技能帮到了你，欢迎点个 Star，让更多人看见它。
