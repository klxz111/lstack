# l-gate 插件 — 把 l-hold 变成硬闸

## 它解决什么

模型的讨好本能会让 `l-hold` 形同虚设——用户随口说"顺便把那个也改了"，Agent 会照做，想不起判定。提示词挡不住，需要工具执行层的拦截。

`l-gate.ts` 用 DSH 的 `tools/pre-execute` waterfall + `fs/edit-intent` gate，在**文件编辑工具执行前**检查判定行有没有输出。没有就抛错否决，工具体根本不跑。

## 依据

DSH 官方 `docs/tool-execution-pipeline.md`：

> `tools/pre-execute` waterfall runs first ... hooks, permission, sandbox ... pre →|deny| denied

waterfall 语义（`docs/cordis-tutorial/04-events.zh.md`）：监听器不调用 `next()` 即短路/否决。

## 安装（需要你在本机终端执行）

沙箱里 `.dsh/profiles/desktop` 的 plugin 注册文件改不动（node_modules 权限），这几步由航宇本机跑：

```bash
# 1. 复制插件到 DSH profile
cp l-gate.ts "C:/Users/LHYZYRX/.dsh/profiles/desktop/plugins/l-gate.ts"

# 2. 在 cordis.patch.yml 注册（打开后找到插件列表，追加一行）
#    - name: './plugins/l-gate.ts'

# 3. 重启 DSH
```

**重要**：这是 developer preview 的插件 API，事件名（`session/message`、`assistant/message`）和 `exec.name` 结构可能随版本变化。装好后先用一个测试会话验证：

1. 开会话，确认锁范围（发 `[l-lock 确认]`）
2. 说"顺便把日志格式改一下"
3. Agent 应该被拦，提示先输出判定行

如果没拦住，说明事件名对不上当前版本——把 DSH 的 session log（`~/.dsh/sessions/`）里对应的事件结构发我，我按实际结构改。

## 当前状态

- ✅ 插件骨架写好，拦截逻辑依据官方文档
- ⚠️ 事件名和 payload 结构需要按你本机 DSH 版本实测校准
- ❌ 尚未安装（需要你在终端执行）

## 没有 hook 时的降级方案

如果插件装不上或事件对不上，`l-check gate` 脚本 + skill 里的软规则仍然是第二道防线——只是靠 Agent 记得跑，不是硬拦。
