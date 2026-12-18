# easy talk

仅手动调用的 Codex 极简回答技能。默认回复正文最多 300 字。结论放在开头，保留影响决策的条件、风险与证据。独立交付物按原要求保留完整内容。

> 思考必须专业、全面、深入；表达必须准确、直观、极简。压缩表达，绝不降低思考质量，不遗漏关键信息。

首层直接回答，重要信息单列提醒。具体内容、详细解释与证据放在同一回答的第二层。重要细节仅见附件时，首层说明影响并明确建议阅读，附上对应入口。

## 使用

安装后在消息中选择或输入 `$easy-talk`，再写问题。

| 要求 | 示例 |
| --- | --- |
| 默认上限 | `$easy-talk 现在能交付吗？` |
| 单次调整 | `$easy-talk 本次 80 字以内，说清楚主要风险。` |
| 对话内调整 | `$easy-talk 本对话 150 字以内。` |
| 临时展开 | `$easy-talk 本次不限字数，举例解释。` |
| 恢复 | `$easy-talk 恢复默认字数。` |

## 本机安装

在仓库根目录将整个 `easy-talk/` 目录放进个人技能目录。以下命令只在没有同名入口时新建链接。

```sh
mkdir -p "$HOME/.agents/skills"
dest="$HOME/.agents/skills/easy-talk"
if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
  ln -s "$PWD/easy-talk" "$dest"
fi
```

[入口策略](easy-talk/agents/openai.yaml) 关闭隐式调用。[技能说明](easy-talk/SKILL.md) 的 `default_chars` 设置默认上限。需要永久调整时修改这个值。临时调整无需改文件。

## 检查字数

用 Python 3 读取标准输入中的可见正文。标点和字母计入，空白不计。请移除排版标记和链接的隐藏地址。

```sh
printf '可以。' | python3 easy-talk/scripts/check_length.py --limit 80
```

省略 `--limit` 时读取默认值。通过返回 0，超限返回 1，输入错误返回 2。技能要求回答者超限重写，脚本只校验字数，不拦截消息发送。

## 下载与许可

[下载 easy talk v1.1.0](https://github.com/youngsongjia/easy-talk/releases/tag/v1.1.0)。解压后将 `easy-talk` 文件夹放入 `~/.agents/skills/`，在 Codex 中手动调用 `$easy-talk`。如果已有同名技能，请先核对版本。

本项目采用 [MIT 许可证](LICENSE)，适用于仓库中的技能说明、配置和检查脚本，包括 v1.0.1。分发时请保留版权声明及许可文本。
