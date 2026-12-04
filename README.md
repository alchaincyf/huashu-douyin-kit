# 抖音百宝箱 · huashu-douyin-kit

基于抖音开放平台的命令行工具（`douyin-open-cli`）做的一个 Agent Skill。装进 Claude Code、Codex、Kimi Code 这类 AI 助手以后，用人话就能让它：

| 玩法 | 你这样说 | 它做什么 |
|---|---|---|
| 照妖镜 | 「给我照一下抖音照妖镜」 | 读你近30天的观看，加上点赞、收藏、关注，算出抖音眼里的你，出一张分享卡 |
| 今日抖音 | 「替我刷一下今天的抖音」 | 按你的兴趣搜当天高赞视频，读完文稿写速览 |
| 丢链接拆爆款 | 「拆解这条抖音」+ 分享口令 | 拉回数据、文稿（约八成视频有）、高赞评论，按五步拆解 |
| 关键词热点 | 「AI编程最近抖音上什么火」 | 关键词近期高赞视频＋文稿（大部分有），聚类成简报 |
| 对标账号 | 「分析一下这个账号」+ 主页分享口令 | 资料＋作品样本，找出他靠什么系列起量、观众是存还是转、标题套路 |
| 作品复盘 | 「复盘我的抖音」 | 互动结构分析、内容分型、CSV 导出、每日快照 |
| 发布助手 | 「把这个视频准备好发抖音」 | 上传视频和封面、组装投稿参数，**停在投稿前**等你确认 |
| 分身上岗 | 「帮我配置抖音AI分身」 | 建分身、读人设、换成你写的人设；开通场景前先讲清协议 |

![照妖镜三种卡片](assets/照妖镜示例.png)

## 它能不能……

用 CLI 0.0.39 实测过的结论（详见 `references/能做与不能做.md`）：

- **替你刷抖音？** 能替你「看」，不能替你「刷」：读得到你的观看历史、能搜能读文稿，但没有推荐流，也没有点赞、关注、收藏的命令。
- **找擦边视频？** 不能。搜到的就是抖音搜索本来会给的内容。
- **替你跟粉丝互动？** 评论能发能回（每条都先给你看）；私信 CLI 还没有命令，只能交给 AI 分身的「私聊」场景。
- **替你发抖音？** 能，默认停在投稿前一步。
- **分身一直在线？** 开通评论或私聊场景后自动回新消息，直到你关掉；不会补回开通前的旧评论。
- **自动去评论别人？** 不做。使用说明禁止批量营销和刷评，本 skill 写死不做。
- **分析别人的账号？** 能，有边界：只用 CLI 拿到的是高赞作品样本，不是全部作品。

## 安装

1. 让你的 AI 助手装上抖音开放 CLI（安装指南：https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md ），扫码登录。
2. 把本仓库放进 AI 助手的 skill 目录（如 `~/.agents/skills/huashu-douyin-kit/` 或 `~/.claude/skills/huashu-douyin-kit/`）。
3. 照妖镜出卡需要 `pip install playwright && playwright install chromium`，其他脚本只用 Python 标准库。

不会装？把这个仓库地址发给你的 AI，让它自己装。

## 你需要知道的

- 扫一次码会一次性授予全部默认权限（包括读观看/搜索历史、发布、分身）。不想用了，在抖音「设置—授权管理」撤销。
- 照妖镜拉下来的原始数据只存在你本机；但 AI 读它写解读时，数据会经过你用的模型服务。
- 所有写操作（上传、投稿、评论、改分身）都会先给你看具体内容再执行；发布默认停在最后一步。
- 实测到的接口事实和坑记在 `experience/经验.md`：观看历史约回看30天、搜索词是加密的、没有播放量和完播率、上传超时写死120秒等。
- 请遵守《抖音CLI开放接口使用说明》：不批量营销、不刷量刷评、不冒充他人；AI 生成的内容发到抖音要标识。本项目与抖音没有合作关系。

## 关注作者

![关注花叔](assets/关注花叔二维码.png)

---

## English

**huashu-douyin-kit** is an Agent Skill built on Douyin's open CLI (`douyin-open-cli`). Once installed in an AI coding agent (Claude Code, Codex, Kimi Code…), it offers eight modes: *Mirror* (how the algorithm sees you, from your own 30-day watch history, likes, favorites and follows, rendered as a shareable card), *Daily digest*, *Breakdown of any video from a share link* (full transcript + top comments), *Keyword trends*, *Competitor account analysis*, *Account review* (engagement structure, CSV export, daily snapshots), *Publish assistant* (uploads and prepares everything, then stops before posting), and *AI avatar persona* setup. All write actions require explicit user confirmation. MIT licensed. Not affiliated with Douyin.
