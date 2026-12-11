# memory/

想让小屋里每个 AI 都知道的事，写成 `.md` 或 `.txt` 放在这个文件夹里：你是谁、最近在忙什么、喜欢什么、家里的规矩。
每次回复前她们都会读到（最多 3000 字，`config.json` 的 `memory.shared_max_chars` 可以改）。

- `memory/*.md`、`memory/*.txt`：所有人都读。
- `memory/<成员 id>/*.md`：只有那一位读，比如 `memory/claude/notes.md`。
- 这个 README 不会被读进去。这个文件夹里你自己的文件不会进 git。

Put anything every resident should know about you in `.md` / `.txt` files here. `memory/<member id>/` is read by
that member only. Your own files in this folder are ignored by git.
