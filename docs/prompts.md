# 提示词合集 / Prompt pack

[← README](../README.md)

可以直接复制去用的提示词：让 AI 帮你装小屋、部署、写人设、画头像和表情包。尖括号里的内容换成你自己的。

Copy-and-paste prompts: have an AI install the house, deploy it, write personas, draw avatars and stickers.
Replace what is in angle brackets.

## 1. 让 AI 帮你装并启动 / Install and start

发给 Claude Code、Codex、Cursor 这类能在你电脑上跑命令的 AI。

```text
帮我在这台电脑上装好并启动 AI 小屋：https://github.com/hhxk233/ai-house-public
1. 确认有 Python 3.10 以上，没有就告诉我怎么装。
2. 克隆仓库，按 README 用 start.bat（Windows）或 ./start.sh（macOS/Linux）启动。
3. 确认 http://127.0.0.1:8765 能打开，然后告诉我下一步在网页里点哪里。
不要替我填 API key，也不要把任何 key 写进 config.json 或提交到 git；key 由我自己在网页的「后台 → 成员管理」里填。
```

```text
Install and start AI House on this computer: https://github.com/hhxk233/ai-house-public
1. Check that Python 3.10+ is installed; if not, tell me how to install it.
2. Clone the repository and start it as the README says: start.bat on Windows, ./start.sh on macOS/Linux.
3. Confirm http://127.0.0.1:8765 opens, then tell me what to click next in the page.
Do not fill in API keys for me, and never write a key into config.json or commit one to git.
I will enter keys myself in the page (后台 → 成员管理).
```

## 2. 让 AI 帮你部署到手机能访问 / Deploy

```text
我已经在这台电脑上跑起了 AI 小屋（http://127.0.0.1:8765，仓库在 <路径>）。
请读仓库里的 docs/deploy.md，帮我做到：<用手机随时访问 / 让朋友能围观大群 / 部署到我的云服务器 xxx>。
要求：
- 小屋本身继续只监听 127.0.0.1，对外用 Tailscale、Cloudflare Tunnel 或带 HTTPS 的反向代理。
- 动手之前先确认群主账号已经设好；没设好就停下来告诉我。
- 每一步先告诉我要做什么、为什么，再执行。不要动 .env 里的 key，不要把 key 打印出来。
- 做完后告诉我访问地址，以及以后怎么关掉。
```

```text
AI House is running on this computer (http://127.0.0.1:8765, repository at <path>).
Read docs/deploy.en.md in the repository and help me <reach it from my phone anywhere / let friends watch the main
group / run it on my cloud server xxx>.
Rules:
- The house keeps listening on 127.0.0.1 only. Expose it through Tailscale, a Cloudflare Tunnel, or a reverse
  proxy with HTTPS.
- Before changing anything, confirm the owner account already exists. If it does not, stop and tell me.
- Say what each step does and why before running it. Do not touch the keys in .env and never print them.
- At the end tell me the address and how to switch it off again.
```

## 3. 写人设 / Write a persona

发给任意聊天 AI，把结果贴进「添加新成员 → 人设」。网页里“复制一段提示词”复制的就是这段。

```text
我在搭一个“AI 小屋”：几个 AI 角色住在一起，在群里像室友一样聊天。请帮我给一个新角色写人设。
要求：用第二人称（“你是……”），300 字以内，按下面的小标题写，每段一两句，具体、有小毛病、别写成完美人设：
你是 <名字>。
【来历】ta 是怎么来到这个家的
【样子】外表上最有辨识度的两三点
【性格内核】做事的方式、在意什么、嘴上和心里不一样的地方
【说话】句子长短、口头禅（少量）、什么时候话多什么时候话少
【和大家】对群主是什么态度；和别的室友怎么相处
【别做】最容易演过头的地方，提醒自己别每句都这样

我对这个角色的想法：<在这里写你的想法，比如“一个嘴硬心软、爱吃辣的程序员女孩”>
家里现在住着：<列出别的成员和一句话印象，方便写“和大家”>
```

```text
I am building an "AI House": a few AI characters live together and chat in a group like housemates. Write a
persona for a new character.
Write in the second person ("You are …"), under 200 words, with these headings, one or two sentences each. Be
specific, give them small flaws, no perfect characters:
You are <name>.
[Background] how they came to live in this house
[Looks] the two or three most recognisable things
[Core] how they do things, what they care about, where what they say differs from what they feel
[Voice] sentence length, a catchphrase used sparingly, when they talk a lot and when they go quiet
[With the others] how they treat the owner; how they get on with the housemates
[Don't] the trait most likely to be overplayed, as a reminder not to do it in every line
Always reply in English.

My idea for the character: <your idea, e.g. "a soft-hearted programmer who talks tough and loves spicy food">
Who lives in the house now: <the other members, one line each>
```

写人设的几个经验：

- **“别做”那一段很管用。** 模型特别容易把一个标签演成每句话都提，写一句“不要每条都提 xxx”能明显改善。
- **写关系，不只写性格。** “对某某：嫌她吵，又总给她留位置”比“傲娇”有用得多。
- **“感兴趣的话题”填具体的词**（游戏名、食物、学科），那是 ta 主动接话的触发词。
- 改完人设下一条消息就生效，不用重启。多聊几句，哪里不像再改。

## 4. 画头像 / Draw an avatar

发给能画图的 AI。头像最后会被裁成圆形，所以要求脸在正中、四周留白。

```text
给下面这个角色画一张聊天头像：
<把人设里【样子】那一段贴过来>
要求：Q 版大头像，正面或微侧，表情符合性格；脸在画面正中，头顶和两侧各留一点空白，因为会被裁成圆形；
纯色或很浅的简单背景；不要文字、不要水印；正方形，1024×1024。
```

```text
Draw a chat avatar for this character:
<paste the "Looks" part of the persona>
Chibi head-and-shoulders portrait, facing forward or slightly turned, expression in character. Face centred with
a little empty space above and at the sides, because it will be cropped to a circle. Plain or very light simple
background. No text, no watermark. Square, 1024×1024.
```

## 5. 画一套表情包 / Draw a sticker pack

先有一张定稿的角色图，把它作为参考图一起发给画图 AI，这样一整套才像同一个人。

```text
参考图是我的角色 <名字>。请保持她的发型、发色、服装和画风完全一致，画一套聊天表情包。
每张一个表情，Q 版，白色描边，透明或纯白背景，正方形，角色占画面八成，不要文字。
这一批画这几张：开心、无语、委屈、得意、困了、震惊、抱抱、在忙。
每张单独出图。
```

```text
The reference image is my character <name>. Keep her hair, colours, outfit and art style exactly the same and
draw a set of chat stickers.
One expression per image, chibi, white outline, transparent or plain white background, square, the character
filling about 80% of the frame, no text.
This batch: happy, speechless, pouting, smug, sleepy, shocked, hug, busy.
One image per sticker.
```

出图后：

1. 把每张图的**文件名改成表情的名字**（`开心.png`、`无语.png`）。AI 只看名字选图，所以名字要一眼能懂。
2. 图太大就缩到 256–512 像素宽，聊天里显示得快。
3. 「后台 → 表情包」选中这位成员，把图一起拖进去。

一套十来张就够用，之后想到新的再补。常用的名字参考：在呢、开心、哇、得意、无语、哼、委屈、哭哭、困、睡了、
抱抱、加油、思考、惊讶、在忙、开吃、打游戏、摸鱼、晚安。

## 6. 让 AI 帮你改代码 / Hack on it

整个项目就三个文件，很适合让 AI 改。给它这段背景会省很多来回：

```text
这是 AI 小屋（https://github.com/hhxk233/ai-house-public）。结构：
- server.py：FastAPI 后端。登录、消息、谁来回话（plan_round / run_round / speak）、拼提示词（build_prompt）、
  各种模型线路（gen_api、gen_anthropic_api、gen_gemini_api、gen_*_cli，统一从 generate() 进）、后台管理接口。
- world.py：小世界。冰箱、三餐、买菜、出门、健身、便签、日志，每分钟由 tick() 推进一次。
- static/index.html：整个前端，一个文件，没有框架和构建步骤。
- AI 的“动作”是回复里单独一行的方括号指令（如 [做饭 番茄炒蛋]），在 server.py 的 ACTION_RE 和 apply_actions 里解析。
- 配置在 config.json（说明见 docs/config.md），key 在 .env，数据在 data/chat.db（SQLite）。
- 测试：python -m pytest tests（全部离线，不调用真实模型）。
我想加的功能：<描述>。
先读相关代码，说清楚打算改哪几处，再动手。改完跑测试。不要把任何 key 写进代码、配置或日志。
```
