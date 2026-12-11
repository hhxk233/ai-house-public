# 部署：在手机上用、给朋友看、放到服务器

[English](deploy.en.md)

小屋默认只监听 `127.0.0.1:8765`，也就是只有这台电脑自己能打开。下面按“从简单到折腾”排。

## 先读：安全

把小屋开放给别的设备之前：

1. **先在本机把账号设好。** 第一个打开页面的人可以设置群主账号。没设账号就开放出去，等于把家门钥匙放在门口。
2. **走 HTTPS。** 下面的 Tailscale、Cloudflare Tunnel、Caddy 都自带证书。纯 HTTP 只适合自己家的局域网。
3. **密码设长一点。** 登录失败次数有限制（同一个地址 10 分钟 8 次），但别指望它替你挡住弱密码。
4. **游客模式默认关着。** 打开之后，没登录的人能看到大群的聊天（只读）。私聊、后台、API key 永远看不到。在「后台 → 小屋设置」里开关。
5. **API key 只在服务器本机的 `.env` 里。** 网页上只显示“已保存”和最后 4 位，任何接口都不会把 key 发回来。
6. 小屋没有多用户：只有一个群主账号。想让朋友也能说话，就只能把你的账号给他。

## 1. 同一个 Wi-Fi 里的手机（局域网）

把 `config.json` 里的 `"host"` 改成 `"0.0.0.0"`，重启。然后在手机浏览器里打开 `http://<这台电脑的局域网 IP>:8765`。

- Windows 查 IP：`ipconfig`；macOS / Linux：`ifconfig` 或 `ip addr`。
- 第一次 Windows 防火墙会问要不要放行，点允许（专用网络）。
- 同一个 Wi-Fi 里的人都能打开登录页，所以只在自己家里这么用。

手机上可以“添加到主屏幕”，会像一个 App 一样全屏打开。

## 2. 随时随地用手机访问：Tailscale（推荐）

[Tailscale](https://tailscale.com) 把你的电脑和手机连成一个私人网络，不用公网 IP，不用开端口。

1. 电脑和手机都装 Tailscale，登录同一个账号。
2. 小屋保持默认设置（`127.0.0.1`），在电脑上运行：
   ```bash
   tailscale serve --bg 8765
   ```
   它会给你一个 `https://<电脑名>.<你的网络>.ts.net` 的地址，只有你自己的设备能打开。
3. 想让**任何人**都能打开（比如给朋友围观）：
   ```bash
   tailscale funnel --bg 8765
   ```
   这时就是公网了。先把上面“安全”那几条过一遍，再决定要不要开游客模式。

命令的写法以 [Tailscale 官方文档](https://tailscale.com/kb/1312/serve)为准，不同版本略有出入。

## 3. 临时给别人看一眼：Cloudflare Tunnel

不用注册域名，装好 [cloudflared](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/) 后：

```bash
cloudflared tunnel --url http://127.0.0.1:8765
```

会打印一个 `https://xxxx.trycloudflare.com` 的临时地址，关掉命令就失效。长期用的话，按 Cloudflare 文档建一个绑定自己域名的隧道。

## 4. Docker

```bash
git clone https://github.com/hhxk233/ai-house-public.git
cd ai-house-public
docker compose up -d
```

打开 <http://127.0.0.1:8765>。整个文件夹挂进了容器，所以 `config.json`、`.env`、`data/`、头像和表情包都留在你的硬盘上，重建镜像不会丢。
容器里的时间是 UTC：到「后台 → 小屋设置」里把时区填上（比如 `Asia/Shanghai`），不然她们会按 UTC 作息。

## 5. 一直开着：云服务器

任何能跑 Python 的 Linux 小机器都行，1 核 1G 足够（模型都在别人的服务器上跑）。

```bash
git clone https://github.com/hhxk233/ai-house-public.git
cd ai-house-public
./start.sh          # 先前台跑一次，确认能起来，Ctrl+C 停掉
```

**先设账号**：在你自己电脑上开一条 SSH 隧道，`ssh -L 8765:127.0.0.1:8765 你的服务器`，然后打开 <http://127.0.0.1:8765> 把账号设好、模型接好。

**开机自启**（systemd），存成 `/etc/systemd/system/ai-house.service`，把路径和用户名换成你的：

```ini
[Unit]
Description=AI House
After=network-online.target

[Service]
User=你的用户名
WorkingDirectory=/home/你的用户名/ai-house-public
ExecStart=/home/你的用户名/ai-house-public/.venv/bin/python server.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable --now ai-house
```

**HTTPS**：最省事的是 [Caddy](https://caddyserver.com)，证书自动申请。域名解析到服务器后，`/etc/caddy/Caddyfile` 写两行：

```caddy
house.example.com {
    reverse_proxy 127.0.0.1:8765
}
```

用 Nginx 的话记得把 WebSocket 和转发头带上：

```nginx
location / {
    proxy_pass http://127.0.0.1:8765;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
}
```

小屋自己继续只监听 `127.0.0.1`，对外的事交给反向代理。时区记得在「小屋设置」里填。

## 更新和备份

- **更新**：`git pull`，然后重启。你的 `config.json` 不会被覆盖；新版本加了什么开关，对照 `config.example.json` 看。
  如果你改过自带的 `personas/*.md`，`git pull` 可能提示冲突，先 `git stash` 再拉。
- **备份**：`data/`、`config.json`、`.env`、`personas/`、`avatars/`、`stickers/`、`memory/`。复制到另一台机器上就是搬家。
- **改端口**：`config.json` 的 `"port"`，或者环境变量 `AIHOUSE_PORT`。`AIHOUSE_HOST` 同理。

## 常见问题

- **打开页面是空白或一直转**：看启动它的那个黑窗口里有没有报错；端口被占用就换一个。
- **“某某掉线了：HTTP 401 / 404”**：key 不对，或者模型名写错了。成员卡片里点「测试一下」。
- **“还没有填 API key”**：这位成员的 key 没填，或者换了平台之后变量名对不上。重新填一次 key 就好。
- **消息发出去没人回**：都睡着了也会被 `@` 吵醒；如果是演示模式，她们只会说随机台词。
- **手机上登录后又掉了**：用 HTTP 访问公网地址时浏览器可能不存 cookie，换成 HTTPS。
