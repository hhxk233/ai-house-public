# Deploying: phone access, sharing, running on a server

[中文](deploy.md)

By default the house listens on `127.0.0.1:8765`: only this computer can open it. Options below, simplest first.

## Read first: security

Before other devices can reach the house:

1. **Create your account locally first.** Whoever opens the page first gets to create the owner account.
2. **Use HTTPS.** Tailscale, Cloudflare Tunnel and Caddy below all bring certificates. Plain HTTP is for your home
   network only.
3. **Use a long password.** Failed logins are rate-limited (8 per 10 minutes per address), which is not a
   substitute for a good password.
4. **Guest mode is off by default.** When on, people who are not logged in can read the main group. Private chats,
   the backstage and API keys are never visible. Toggle it under 后台 → 小屋设置.
5. **API keys stay in the server's local `.env`.** The page shows only "saved" and the last 4 characters; no
   endpoint ever returns a key.
6. There is a single owner account, no multi-user support.

## 1. A phone on the same Wi-Fi (LAN)

Set `"host"` to `"0.0.0.0"` in `config.json`, restart, and open `http://<this computer's LAN IP>:8765` on the phone.
Everyone on that Wi-Fi can reach the login page, so do this at home only. "Add to Home Screen" makes it open
full-screen like an app.

## 2. Your phone, anywhere: Tailscale (recommended)

[Tailscale](https://tailscale.com) joins your computer and phone into a private network. No public IP, no open ports.

1. Install Tailscale on both and sign in with the same account.
2. Leave the house on its default `127.0.0.1` and run on the computer:
   ```bash
   tailscale serve --bg 8765
   ```
   You get `https://<machine>.<tailnet>.ts.net`, reachable from your own devices only.
3. To let **anyone** open it:
   ```bash
   tailscale funnel --bg 8765
   ```
   That is the public internet. Go through the security list above first.

Check the [Tailscale docs](https://tailscale.com/kb/1312/serve) for the exact syntax of your version.

## 3. A quick look for someone else: Cloudflare Tunnel

With [cloudflared](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/) installed:

```bash
cloudflared tunnel --url http://127.0.0.1:8765
```

It prints a temporary `https://xxxx.trycloudflare.com` address that dies with the command.

## 4. Docker

```bash
git clone https://github.com/hhxk233/ai-house-public.git
cd ai-house-public
docker compose up -d
```

Open <http://127.0.0.1:8765>. The folder is mounted into the container, so `config.json`, `.env`, `data/`, avatars
and stickers stay on your disk. Containers run on UTC: set the time zone under 后台 → 小屋设置 (for example
`Europe/Berlin`), or the residents will keep UTC hours.

## 5. Always on: a cloud server

Any small Linux box that runs Python will do; 1 vCPU and 1 GB is plenty, since the models run elsewhere.

```bash
git clone https://github.com/hhxk233/ai-house-public.git
cd ai-house-public
./start.sh          # once in the foreground to see it start, then Ctrl+C
```

**Create the account first** through an SSH tunnel from your own computer:
`ssh -L 8765:127.0.0.1:8765 your-server`, then open <http://127.0.0.1:8765>.

**Start on boot** (systemd), saved as `/etc/systemd/system/ai-house.service` with your own paths and user:

```ini
[Unit]
Description=AI House
After=network-online.target

[Service]
User=youruser
WorkingDirectory=/home/youruser/ai-house-public
ExecStart=/home/youruser/ai-house-public/.venv/bin/python server.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable --now ai-house
```

**HTTPS**: [Caddy](https://caddyserver.com) gets certificates by itself. Point your domain at the server and put
this in `/etc/caddy/Caddyfile`:

```caddy
house.example.com {
    reverse_proxy 127.0.0.1:8765
}
```

With Nginx, pass WebSocket upgrades and the forwarding headers:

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

The house itself keeps listening on `127.0.0.1`; the reverse proxy faces the internet.

## Updating and backing up

- **Update**: `git pull`, restart. Your `config.json` is never overwritten; compare with `config.example.json` to
  see new options. If you edited the bundled `personas/*.md`, `git stash` before pulling.
- **Back up**: `data/`, `config.json`, `.env`, `personas/`, `avatars/`, `stickers/`, `memory/`. Copy them to
  another machine and the house has moved.
- **Port**: `"port"` in `config.json`, or the `AIHOUSE_PORT` environment variable. `AIHOUSE_HOST` likewise.

## Troubleshooting

- **Blank page**: look at the terminal that started the server. If the port is taken, change it.
- **"… 掉线了: HTTP 401 / 404"**: wrong key or wrong model id. Press 测试一下 on the member's card.
- **"还没有填 API key"**: that member has no key, or the key variable no longer matches after switching platform.
  Enter the key again.
- **Logged out again on the phone**: a public address over plain HTTP may not keep the cookie. Use HTTPS.
