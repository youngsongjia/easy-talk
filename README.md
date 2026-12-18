# easy talk

**想得深入，说得简明。**<br>
**Think deeply. Answer clearly and briefly.**

easy talk 是一款手动调用的 Codex 技能。先给结论，再单列会影响决定的条件和风险。默认每次回复最多 300 个非空白字符，可按需调整。单独交付的报告和附件仍按你的要求写完整。

easy talk is a Codex skill you invoke manually. It leads with the answer and flags conditions and risks that could change your decision. Replies default to a limit of 300 non-whitespace characters. You can adjust the limit, and separate reports and attachments keep their requested length.

## 回答示例 · Example

> **你**　`$easy-talk 报价在预算内，但没算运费。今天能签吗？`<br>
> **回答**　建议先确认含运费的总价再签。<br>
> **重要提醒**　运费可能让总价超出预算。请供应商补一份含运费的报价。

> **You**　`$easy-talk The quote is within budget but excludes shipping. Can we sign today?`<br>
> **Reply**　Confirm the total cost before signing.<br>
> **Important**　Shipping could put you over budget. Ask the supplier for a quote that includes it.

需要展开时，解释和证据放在同一回复的下一层。关键细节在附件里时，开头会说明影响，并指明应读的章节或页码。

When you need more detail, the explanation and evidence follow the short answer. If a key detail is in an attachment, the opening tells you why it matters and where to look.

## 使用 · Usage

安装后选择或输入 `$easy-talk`，再写问题。默认只对本轮生效。<br>
After installation, select or type `$easy-talk` before your question. By default, it applies to one reply.

| 中文 | English |
| --- | --- |
| `$easy-talk 现在能交付吗？` | `$easy-talk Can we deliver now?` |
| `$easy-talk 本次 80 字以内，说清楚主要风险。` | `$easy-talk Explain the main risk in 80 characters or fewer this time.` |
| `$easy-talk 本对话每次回复限 150 字。` | `$easy-talk Keep each reply in this chat to 150 characters or fewer.` |
| `$easy-talk 本次不限字数，举例解释。` | `$easy-talk Skip the limit this time and explain with an example.` |
| `$easy-talk 恢复默认字数。` | `$easy-talk Restore the default character limit.` |

## 安装 · Installation

[下载 / Download v1.1.1](https://github.com/youngsongjia/easy-talk/releases/tag/v1.1.1)

解压后将 `easy-talk` 文件夹放入 `~/.agents/skills/`。若已有同名技能，先核对版本。<br>
Unzip the download and place the `easy-talk` folder in `~/.agents/skills/`. If it already exists, check the installed version first.

也可在仓库根目录运行以下命令创建符号链接。已有文件或链接会保留。<br>
Alternatively, run these commands from the repository root to create a symbolic link. Existing files and links are left untouched.

```sh
mkdir -p "$HOME/.agents/skills"
dest="$HOME/.agents/skills/easy-talk"
if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
  ln -s "$PWD/easy-talk" "$dest"
fi
```

[入口配置](easy-talk/agents/openai.yaml)关闭了自动调用。要永久调整上限，请修改[技能说明](easy-talk/SKILL.md)中的 `default_chars`。<br>
The [configuration](easy-talk/agents/openai.yaml) disables automatic activation. To change the default limit permanently, edit `default_chars` in [SKILL.md](easy-talk/SKILL.md).

## 检查字数 · Check reply length

用 Python 3 检查可见正文。每个汉字、字母、数字和标点各计一个字符，空白不计。请先去掉排版标记和隐藏的链接地址。<br>
Use Python 3 to check the visible text. Each Chinese character, letter, digit, or punctuation mark counts as one character. Whitespace is ignored. Remove formatting markup and hidden link URLs first.

```sh
printf '可以。' | python3 easy-talk/scripts/check_length.py --limit 80
printf 'Yes.' | python3 easy-talk/scripts/check_length.py --limit 80
```

省略 `--limit` 时使用默认值。退出码为 0（通过）、1（超限）或 2（输入错误）。脚本只检查长度，超限时由助手重写。<br>
Omit `--limit` to use the default. Exit codes are 0 for success, 1 for an overlong reply, and 2 for invalid input. The script only checks length. The assistant rewrites replies that exceed the limit.

## 许可 · License

[MIT 许可证](LICENSE)适用于技能说明、配置和检查脚本，包括 v1.0.1。分发时请保留版权声明和许可文本。<br>
The [MIT License](LICENSE) covers the skill instructions, configuration, and length checker, including v1.0.1. Keep the copyright notice and license text when redistributing.
