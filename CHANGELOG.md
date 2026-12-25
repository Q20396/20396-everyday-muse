# Changelog

## v0.7.0-beta5 — 2026-12-25（beta，未发正式 Release）

- 排版分 A/B 两式：A 式阅读障碍专业竖排（一个信息一行、行间空行），B 式普通排版；客户安装后自选，没表态用 B 式。
- 自查删减：与 Muse 自带技能细比无整节重复，合并内部重复章节，408→394 行。
- Codex 外援分两档都保留：云端设备码登录（默认）与本地桥（高级版）；双登录说明（账号额度共享、会话文件不互通、同一任务不许两边同时跑、本地掉线调用不了）；云端外援定位（协助 Muse、长任务在云端、读不了本地/网盘、装哪档客户自决）。

## v0.7.0-beta4 — 2026-12-24（beta，未发正式 Release）

- 「ADHD 与阅读障碍友好排版」加 5 条硬规则：一句结论单独成行、只给一个首选（备选最多一个一行）、不绕圈推翻自己（改结论明说原因）、每段最多两行、用户说「简单点」只回结论加一行理由。
- 外援执行层状态不变：Gemini 可用自备 key，Codex 桥开发中暂不可用，beta 不转正。

## v0.7.0-beta3 — 2026-12-24（beta，未发正式 Release）

- 新增「反向找活审计」：新客户装完提议跑一次、之后每月一次，只读审计近30天授权来源，输出最多10件可接管的活（证据、接管方式、权限分级、执行指令），逐项审批后才建自动化，外发与扣费仍每次确认。
- 新增「订阅审计」：扫过去6个月收据与续费通知列成表（服务名、月费、下次扣款日），查不到留空不编，取消必须用户逐项点头。
- 新增「可疑信息核查」：不点链接、不拨信息里的号码，核发件人域名/广告主/催促话术，未披露写未知，只走官方渠道核实；明显冒充官方的按事先授权删除并报告，拿不准不删。
- 新增「数据源边界」：碰用户资料前声明授权范围并列文件清单，回答分开标「材料里写的」与「需另行查证的」，敏感资料只列清单不抄正文。
- 外援执行层状态不变：Gemini 可用自备 key，Codex 桥开发中暂不可用，beta 不转正。

## v0.7.0-beta1 — 2026-12-22（beta，未发正式 Release）

- 新增「可选：外援执行层（beta）」：客户电脑在线时，Muse 可把长、复杂任务派给 Codex（经本地 Worker Bridge 桥）或用户自己的 Gemini 付费版（云端 API，不需要桥，沿用「可选：Gemini 外援」规则）。Muse 主脑派单并验收，外援自报完成不算完成。
- 安全门禁：首次安装配对码、每单用户批准、目录白名单、超时杀整个进程树、队列最多 5 单与日志上限、结果包带改动文件清单；桥本身不联网、不外传。
- 没装桥、电脑不在线、没有 Codex 或不想折腾的用户整节忽略、不推销；beta 未经大规模验证，先小任务试通，门禁不过不转正。

## v0.6.0 — 2026-12-22

- 新增「对话状态检测」：用户说「状态检测」「你降智了吗」「上下文还剩多少」时，先查真实上下文占用（查不到写未知，不猜），再列有证据的问题（用户纠正、重复错误、前后矛盾、忘记已确认指令、话题串线、遗漏未完成事项），只给三档结论（继续 / 继续但收束 / 整理交接并开新对话），不打 0～100 分。
- 新增「年终复盘与明年押注」：先拉日历、邮件、目标完成情况等真实证据再反思，八个领域当防偏科清单逐项过，目标筛选到最多 5 个核心，义务型事项进维护清单，其余明确搁置并写复审时间；落地走 Goals 页目标加季度检查，梦想板可选、目标定稿后才出图。
- 新增「可选：Gemini 外援」：没 API、没余额或不想充值的用户直接忽略、不推销；有条件时 Muse 主脑、Gemini 只当外援，附 Google API 实操规则（key 放请求头、thinking 收费、报错状态码处理）。
- 「做事纪律」新增门禁与退役：多步或有后果的任务动手前写目标、最可能的错法、先核证据、完成证据和不做什么；报完成必须有环境痕迹；规则定期复审，连续没触发或已被 Muse 自带能力覆盖的列为退役候选。
- 瘦身：核心 SKILL.md 从 471 行减至约 286 行，与 Muse 自带技能重复的操作教程压缩为分工与验收规则；外部技能清单移至 references/external-skills.md 按需读取。
- 会员权益自动匹配补强：经用户同意后直接登录官网同口径对比第三方平台，给对比表和明确建议，不只是提醒。
- 删除规则细化：与 Muse 自带能力重复的内容删除前先逐项细比（触发、判断标准、证据要求、落地方式），只沾边或只覆盖执行层的不删。

## v0.5.0 — 2026-12-19

- 新增「会员权益自动匹配」：新客户问信用卡类型（只问类型不问卡号），请客户发酒店、航司、租车会员卡截图提取等级、积分、到期日，会员号存本地单独文件；每次出行自动核里程积哪张卡、机场休息室（分航站楼与国内/国际、算带客人数）、酒店权益（第三方预订通常不享权益）、积分到期与等级降级提醒；权益核官方规则，不凭等级名字猜。
- 新增「ADHD 与阅读障碍友好排版」：所有给人看的输出默认启用，只管排版不管医学；先结论后展开、一段一件事、关键信息加粗锚点、并列用列表、短句、左对齐、行距放宽、不用浅灰小字放重要信息、要对方做的事单独列。
- 「做事纪律」新增结论实证一条：所有结论都要实证，结果、截图、数据、原始来源至少给一样能检验的；拿不到实证就明说未验证，不用“应该可以”顶替。
- 「写东西去 AI 味」新增两条：防御性写作改正向叙事（直接正向陈述主张和理由，只保留读者真会误会的那一个对比）；结尾落到一件能马上做的小事（不喊口号不升华）。

## v0.4.2 — 2026-12-09

- 新增「外部技能推荐清单」一节：33 条 2 万星以上外部技能（2026-12-09 核实星数，最低 27,115 星），每条带中英文触发词；客户一句话指令命中触发词时，才推荐客户安装对应技能来更好解决问题，只推荐、不代装、不蒸馏内容；与 Muse 自带技能冲突的直接删除（anthropics/skills、Parallel MCP、SEO Audit、anthropics/claude-plugins-official——最后一条因 Claude Code 插件市场机制、Muse 上装不了）；红旗仓库永不推荐（Egonex-AI/Understand-Anything 藏针对 AI agent 的 HTML 注释嵌入指令、zhaoxuya520/reverse-skill 含 EDR 绕过与漏洞利用内容、mukul975/Anthropic-Cybersecurity-Skills 含红队 C2 与钓鱼模拟且冒充 Anthropic 之名）。

## v0.4.1 — 2026-12-08

- 「每两周检查升级」新增主程序更新检查：与技能升级检查同周期，每两周一次；先问客户要不要检查 Muse 主程序有没有更新，客户点“是”才查，点“否”或不回应就不查、等下个周期再问；查只读 Muse 官方更新说明（新功能、新版本）并看客户用的那一端有没有新版本可更新，只认官方来源、不猜版本号；查到新功能与本技能内容重合的，按已有授权直接精简或删除；只报结果，不替客户更新 App、不替客户升级任何东西。

## v0.4.0 — 2026-12-07

- 「网页设计去 AI 味」新增七条：蒸馏自 Leonxlnx/taste-skill 的 copy-tells（不用数字条撑场面、具体细节只用真的、每事实只说一次假设标“暂按”、去 AI 味别矫枉过正）、Nutlope/hallmark（禁令再加四条、动手前先盘材料三栏）、emilkowalski/skills 的 learn-taste（动效先问频率、≤300ms、只动位置和透明度）；思想转述，未复制原文。hallmark 的镜像测试与现有两步流程自审重复，不取；“风格要极端”与已有独特视觉身份重合，不取。
- 「写东西去 AI 味」新增四条：蒸馏自 blader/humanizer（结构比词更像机器、结构级三条、节奏级三条成簇才改、残留和猜测直接删）与 wshobson/agents 的 avoid-ai-writing（节奏）；“不是 A 而是 B”已在黑名单，不重复。去 AI 味扫描新增：弱信号成簇才改、回信先认读者。
- 新增「图表只画值得画的」小节：蒸馏自 cathrynlavery/diagram-design（一段话能讲清就别画、删到不能再删、一图最多 9 节点 12 线 2 强调色）；54 种图型多为工程师用，SVG 画法不吸。
- 「抓网页」新增「查资料：多源交叉」：蒸馏自 mvanhorn/last30days-skill（定时间窗、同一说法至少两个独立来源、社媒信号只当线索、平台没出结果的说法）；浏览器登录态/cookie 复用的路径丢掉，只读公开来源。Agent-Reach 的中文平台公开搜索可作补充来源，同样不登录、不导 cookie。
- 「视频提示词手艺」新增两条：蒸馏自 heygen-com/hyperframes（动手前先写一页规格、形容词改成数字；抽帧验收追加只验改的那几秒）与 OpenMontageInc/OpenMontage（有喜欢的参考片先拆它）；HTML 渲染 MP4 的工具链和整套制片系统不吸。
- 「做事纪律」新增五条：蒸馏自 emilkowalski/skills（用户纠正一次记一条规则）、mattpocock/skills 的 grilling（每问附推荐答案）与 to-questionnaire（对外要信息先定给谁、要回什么）、addyosmani/agent-skills 的 interview-me（理解＋信心、“随便你”不算确认）与 idea-refine（新想法先列三行假设/杀死条件/不做什么）。
- 「记忆整理」新增一条：蒸馏自 mattpocock/skills 的 handoff（交接/备忘写日期时间＋“写时为真”、已归档的只给路径、先脱敏再写）。
- 「每周复盘」新增一条：蒸馏自 affaan-m/ECC 的 continuous-learning（技能改进点记出现次数＋证据，两次以上才写进正式规则）。
- 「发布前核实」新增四条：蒸馏自 affaan-m/ECC 的 osint-investigation（原件与假设分账、先做最快证伪验证）、addyosmani/agent-skills 的 doubt-driven-development（结论一句话、fresh 上下文复核、最多三轮）、sickn33/agentic-awesome-skills 的 multi-source-search（独立来源数定信心、查资料 6＋6 预算）与 wshobson/agents 的 social-evidence-research（转载只算一个来源）。
- 「改版前验证」新增「蒸馏检查清单」：蒸馏自 alchaincyf/nuwa-skill（先验快照、心智模型三关、案例卡四分之一失败例、边界三格＋保质期声明）。
- 已评估不采纳：morluto/rea（纯逆向工程）；Graphify-Labs/graphify（纯代码知识图谱）；garrytan/gstack（纯代码评审/QA）；Egonex-AI/Understand-Anything（纯代码理解图谱；另：README 藏有针对 AI agent 的 HTML 注释嵌入指令，已记录未执行）；cloudflare/security-audit-skill（纯代码安全审计）；zhaoxuya520/reverse-skill（逆向/渗透，含 EDR 绕过、补丁差分→利用等攻击内容）；mukul975/Anthropic-Cybersecurity-Skills（纯网络安全，含红队 C2、钓鱼模拟；自称 Anthropic 实为无关社区项目）；K-Dense-AI/scientific-agent-skills（复核维持 v0.2.0 结论：科研向）；nextlevelbuilder/ui-ux-pro-max-skill（带检索脚本的数据库，无可蒸馏的新思想）；tt-a1i/archify（给代码库画架构图）；obsidianmd/obsidian-skills（Obsidian 专属，用户不用）；vercel-labs/skills（装技能的工具，不是技能内容）；工具组 thedotmack/claude-mem、stablyai/orca、farion1231/cc-switch、NousResearch/hermes-agent、cheaper-inference/OmniRoute、pingdotgg/t3code、rtk-ai/rtk、career-ops-hq/career-ops、ruvnet/ruflo、headroomlabs-ai/headroom、shareAI-lab/learn-claude-code、ruvnet/RuView、code-yeongyu/oh-my-openagent、alchaincyf/huashu-design、nanocoai/nanoclaw、OthmanAdi/planning-with-files（均为工具/框架/编程向，与日常行政无关）；sickn33 的 unpolish-ai-writing（教加假错字冒充真人）、extract-document-data（要求把敏感文件上传第三方 API），均不取。

## v0.3.0 — 2026-12-07

- 新增「做事纪律」一节：蒸馏自 obra/superpowers（动手前先复述理解、多步任务先写短计划、执行偏离记一笔、出问题先找根因一次只改一个变量、三次失败停手、报完成拿新鲜证据、收到纠正先核实）、DietrichGebert/ponytail（只做够用的、回答结尾写明未查项与风险、发前自查删开场白客套、审改动分级）、Karpathy 方法论（只做够用的、多步任务先定可验完成标准）、i-have-adhd（多步任务编号、结尾只给一个两分钟内可做的下一步、次要问题别插进主答案）；思想转述，未复制原文。编程流程（git worktrees、TDD 全套、另派 reviewer）不吸。
- 「财务对账」新增两条：蒸馏自 marketingskills/analytics（算数要算不要目测：总数比率差额用脚本或表格从行数据算、第二种口径复核）与 attribution（归因只是方向不是真相：只认去重后的真实总数）。CRO/SEO/定价/冷邮件等卖方方法论不取（用户无网站、是买方不是卖方）。
- 「每周复盘」新增两条：蒸馏自 alirezarezvani/claude-skills 的 weekly-review（GTD 三段式：先清、再对现、最后想新，具名下一步收尾，限时 60–90 分钟）与 anthropics/claude-plugins-official 的 receipts（只列有证据的交付，不估省了多少时间/多少钱）。该合集其余 400+ 技能多为编程/企业/团队管理向，不取；脚本类不装。
- 「发布前核实」新增两条：蒸馏自 anthropics/skills 的 doc-coauthoring（长文/重要信函加读者测试）与 alirezarezvani/claude-skills 的 deepread（精读核验用主张—证据台账，置信度四档，不编数字）。Anthropic 官方库其余技能：docx/pdf/xlsx/pptx 均已被 Muse 自带 documents 技能涵盖，不加；mcp-builder、theme-factory、brand-guidelines、internal-comms、slack-gif-creator、web-artifacts-builder、webapp-testing、claude-api 均为编程向或与现有去 AI 味规则冲突，不取。
- 「改版前验证」新增两条：蒸馏自 ponytail（加东西前先过梯子：现成→系统自带→已装的→最后才写最少的新东西；删比加好，SKILL.md 只留“为什么”）。本次自查：现有各行仍各有其位，无值得删的旧行，新增的“删比加好”作为以后刹车。
- 已评估不采纳：Imbad0202/academic-research-skills（学术论文全流程，与用户无关）；Donchitos/Claude-Code-Game-Studios（游戏开发，无关）；elementalsouls/Claude-BugHunter（漏洞挖掘/红队，无关）；lemomo-ai/lemo-opuscar（电影风格，无关）；patch-gg/pixelfx（像素画，无关）；rehan-remade/universal-modder（游戏改装，无关）；anthropics/claude-plugins-official 其余 300+ 插件（编程/企业/厂商集成向；iMessage 等频道插件要直读消息库或跑常驻服务，不取）；marketingskills 的 copy-editing 七遍扫描（与已有 A/B/C 诊断＋三问关卡重复）、emails 序列（他写单封信不是自动化序列）、marketing-psychology 清单（通用思维工具，Muse 自带已能做到）。

## v0.2.0 — 2026-12-07

- 「写东西去 AI 味」新增去 AI 味扫描工作流：蒸馏自 zenstory-ai/oh-story-claudecode 的 story-deslop（MIT，思想转述，未复制原文）——扫描定位→按授权改→复扫闭环（最多三轮、零命中才算过、改前备份）；补两类新信号（声音反差、陈词密度）；硬规则“不靠加微动作/材质穿搭/空镜摆设/硬造冲突伪装真人感”。网文术语和脚本不吸。
- 「写东西去 AI 味」新增拆自己旧稿（改稿前诊断）：蒸馏自同仓库 story-short-analyze——先抓一句话故事核、从读者体验反推手法、结论必附实证（没有就写“源文没有”）、提炼结构写明边界；用来拆科幻稿、小红书稿这类自己的旧稿。“付费卡点”“竖屏网感”等网文术语和长篇连载内容不吸。
- 新增「改版前验证」（轻量版）：蒸馏自 Anthropic 官方技能库 skill-creator（思想转述）——每次改版写 2–3 条真实测试提示、有技能/无技能双路跑一遍对比再发布；description 写得比实际略 pushy 防漏触发；SKILL.md 保持 500 行以内，超了拆 references/。grader/benchmark 脚本全套不吸。
- 已评估不采纳：jasonbitsmith/muse-skills（只有 README、无 SKILL.md，每条塞邀请码，还教导出登录 Cookie）；ScrapeCreators/social-media-research-skills（无小红书、依赖付费 API、绕平台 ToS）；K-Dense-AI/scientific-agent-skills（科研向，与用户无关，通用类已被 Muse 自带技能覆盖）；f/prompts.chat（提示词堆砌，用户不要）；Anthropic 官方库其余技能与 Muse 自带重复的按规则不加。

## v0.1.9 — 2026-12-07

- 新增「写东西去 AI 味」：蒸馏自 Corey Haines 的 marketingskills/copywriting（MIT，方法论转述，未复制原文）——先诊断再动手（A/B/C）、从输入里读出品味、拆成命名单元再锁定、三问关卡（画面/可证伪/换位测试）、亮点只留一两处、改前自问“更好还是只是不同”、主张必须有据且被拒写明解锁条件、AI 味黑名单（对比揭示、否定清单、拖尾堆叠、自问自答、套话开头、短文案破折号）；接 LHE/InkOS 审稿流程（事实审稿用三问关卡，表达审稿用黑名单）。落地页结构、标题公式、CTA 公式不吸。
- 新增「抓网页」：蒸馏自 Scrapling 技能（方法转述）——升级路线（最小手段优先：解析→HTTP→登录会话→反爬→渲染→爬取）、CLI quick path（默认 `--ai-targeted`）、安全先行（robots.txt/ToS、不绕 paywall 和验证码）、输出先清洗、cookie 只存本地、超时单位坑点、用时再装；Muse 自带的 browser.open 读不了 Cloudflare、渲染不了 JS 的 SPA、做不了批量登录后爬取。
- 已评估不采纳：SEO Audit（southwellmedia/seo-audit）——方法论是真的、Muse 也没有，但它是给 SEO 代理商卖方案用的，用户没有要审计的网站；以后发布公开网站再补 AI 搜索可见性抽查。

## v0.1.8 — 2026-12-07

- 新增「网页设计去 AI 味」：蒸馏自 Anthropic 官方技能库 frontend-design 的方法论（思想转述，未复制原文）——设计主理人姿态、立足题材、Hero 与字体原则、三条排版禁令、5 种 AI 套路黑名单、两步流程（先出方案自审独特性再写代码）、克制与文案规则；Muse 的 artifact 只管搭建，不管设计审美。
- 新增「视频提示词手艺」（短节）：通用手艺，与模型无关——定镜契约、参考图角色分配、分阶段脚本、写动作不写结果、肯定状态不用否定、CHARACTER FIRST、三段式、抽帧验收；Seedance 专属语法和模型路由表不适用，已丢掉。
- 已评估不采纳：Parallel MCP（联网搜索·网页抓取）与 Muse 自带的 browser.search / browser.open 完全重叠，且要接第三方 MCP、多一个隐私面、免费额度限流，按 v0.1.7 的对照规则直接不加。

## v0.1.7 — 2026-12-06

- 精简：对照 Muse 自带能力删冗余——删除「提示词教练七条」「直接复制用的提示词」「Alternatives for better results」三节；「Available connectors」不再写死 4 个连接器，改用 connector_search 现查；删邮件检查里复述连接器名字的一句；删 README 里跟本技能无关的周五交付例子。
- 检查升级新增规则：每次检查升级前，先对照 Muse 自带的技能和能力，发现冲突或 Muse 已完善相关技能时，精简或删除 GitHub 上重复的文字或功能，只留 Muse 没有的规矩和流程。
- 检查升级的节奏从每周改为每两周，与已设好的定时检查任务一致；首次安装验证里的当前版本号更新为 v0.1.7。

## v0.1.6 — 2026-12-06

- 邮件检查新增航司酒店会员规则：查邮件时留意航空公司与酒店集团的会员号、里程/积分余额与到期日，号码只存单独文件、不写进记忆正文，积分快到期时提醒；用户导入行程、机票信息时，对照已记的常旅客号码，结合航司联盟与积分到期情况，分析这次积分放哪家最划算，给单一首选加理由；住酒店时提醒用户要不要给酒店写信/发邮件，附上会员号与等级或提特殊要求，只给建议和草稿，发送前须用户点头。
- 首次安装验证里的当前版本号更新为 v0.1.6。

## v0.1.5 — 2026-12-06

- 记忆整理新增通讯录核对规则：记人名时先礼貌问用户能不能查一下通讯录，用户同意后才查，不同意或不回应就不再问；查到同一个人（名字、电话或邮箱能对上）就把通讯录里的信息同步记进这个人的人名档案，有多个疑似的先让用户确认，不猜；查不到就只记用户给的；通讯录只在本地查，不发到别处。
- 首次安装验证里的当前版本号更新为 v0.1.5。

## v0.1.4 — 2026-12-06

- 记忆整理新增记人名规则：中文名、英文名、昵称一起记；容易混淆时（重名、关键联系人）再问出生年月日（至少到年份），礼貌问用户要不要详细添加，不回应就不再问；收集时告诉用户只保存在本机，不会发到别处；写信或邮件默认只写英文姓名，不写昵称、生日、中文名、血型这些，除非用户明确要求。
- 首次安装验证里的当前版本号从 v0.1.1 更正为 v0.1.4。

## v0.1.3 — 2026-12-05

- 邮件检查补上早报规则：每天 08:30 出早报，查双邮箱当天新邮件并按截止日核对在跟线程，无变化不打扰。（此前只写了每 10 分钟巡查的示例配置）

## v0.1.2 — 2026-12-04

- 新增「提示词教练七条」：目标定大、先复述再执行、一次只问一个问题挖出没说的信息、表达不清时先给 8–12 个专业词、任务做深不做大、结论要可验证的证据、重写完沉淀成可复用的技能。来源：小红书“土豆姐”视频分享的 Grok Bot 负责人 Lauren 的 7 条原则。

## v0.1.1 — 2026-12-04

- 新增「先说清楚：怎么跟用户说话」：先给一句人话结论再展开、要判断给单一首选、一次只问一个关键问题、报错公开更正。
- 新增「查不到 ≠ 没有」：空结果先区分是真没有还是查失败了（限流、断网、权限）；教训来自 2026-12-04 GitHub API 限流被误读为没有 Release。
- 邮件检查补上实战规则（示例配置）：双邮箱、每 10 分钟巡查、09:00–21:30 简报窗口、水位文件去重、水位超过 24 小时未更新要提醒。
- 新增「首次安装验证」：从正式 Release 装，不用 main 分支；附四项自检清单。
- `skill.yaml` 增加 `version` 字段；每周升级检查改为比对该字段与最新正式 Release 标签，Release 须附 changelog。
- README 增加「安装」和「装完先改这几处」清单。

## v0.1.0 — 2026-11-23

- 首个正式版：8 个日常功能（邮件检查、每周复盘、脱敏、交付核验、财务对账、历史价检查、记忆整理、发布前核实），全部用 Muse 已连接的命令行工具直接做。
- 明确对外发送、删除及记忆变更的授权边界；脱敏使用副本，保留原件。
- 支持用户在 Muse 中另行设置每周版本检查，发现正式新版时询问是否升级，明确同意后才更新。
