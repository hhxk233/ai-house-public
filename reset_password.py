"""Change the login password. Stop the server first, then:
    Windows:      .venv\\Scripts\\python.exe reset_password.py
    macOS/Linux:  .venv/bin/python reset_password.py
"""
import getpass
import secrets
import sys

sys.argv = sys.argv[:1]
import server  # noqa: E402  (reuses the same hashing and database)

row = server.db.execute("SELECT name FROM users").fetchone()
if not row:
    sys.exit("还没有账号：直接启动服务，在网页上设置。 / No account yet: start the server and set one up in the page.")
pw = getpass.getpass(f"给 {row['name']} 设新密码（至少 8 位） / new password (8+ characters): ")
if len(pw) < 8 or pw != getpass.getpass("再输一次 / again: "):
    sys.exit("太短，或两次不一致，没有改。 / Too short or not the same twice; nothing changed.")
salt = secrets.token_hex(16)
server.db.execute("UPDATE users SET salt=?, hash=? WHERE name=?", (salt, server.hash_pw(pw, salt), row["name"]))
server.db.execute("DELETE FROM sessions")
server.db.commit()
print("改好了，所有设备需要重新登录。 / Done. Every device has to log in again.")
