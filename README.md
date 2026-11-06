# PDF Translate · 双语并排版

面向 Codex 等支持本地文件和 Python 的 Agent 的 PDF 翻译 Skill。当前聊天模型分批翻译，脚本负责提取、记录、排版和校验；无需配置外部翻译 API 或密钥。

## 来源与改动

本项目基于 [AIKONG2024/paper-translate-agent-skill](https://github.com/AIKONG2024/paper-translate-agent-skill) 的 `pdf-translate` Skill，保留原作者及 [MIT 许可](LICENSE)。依赖 PDFMathTranslate / pdf2zh；其许可及第三方说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

与上游原版相比：

- 双语模式从原文页与译文页交替，改为每页左侧原文、右侧译文，方便逐页对照。
- 更新双语 PDF 的页面数量、尺寸和预览校验，并预览译文半页；保留纯译文模式。
- 加入合成 PDF 的并排布局测试和下面的原创示意图。示意图是自制样例，不是论文翻译质量的展示。

原版的分批翻译、断点续传、输出验证和模型不调用外部翻译服务的工作流程继续保留。排版依赖文本型 PDF；扫描件需先 OCR，复杂排版和译文准确性仍需人工检查。

## 效果示意

以下图片由自制样例 PDF 经并排合成生成，左为原文、右为译文。

![双语对照示例一](docs/images/example-1.png)
![双语对照示例二](docs/images/example-2.png)
![双语对照示例三](docs/images/example-3.png)

## 使用

将 `pdf-translate/` 放入 Agent 可发现的 skills 目录，然后请求 Agent 翻译本地 PDF，默认生成左右并排的双语对照。Agent 按 [SKILL.md](pdf-translate/SKILL.md) 完成批次翻译与校验。需要 Python 3.11 或 3.12、可读写的本地文件和运行 shell/Python 的能力；首次 setup 需要下载依赖和模型资源。

手动初始化示例（在仓库根目录执行）：

```sh
python3 pdf-translate/scripts/run.py doctor --json
python3 pdf-translate/scripts/run.py setup --json
python3 pdf-translate/scripts/run.py prepare --source /path/to/paper.pdf --job-dir jobs/example --source-lang en --target-lang zh --output-mode bilingual
```

`prepare` 后由当前聊天模型按 `next` / `submit` 批次翻译，再执行 `render` 和 `validate`；完整协议及恢复方式见 [SKILL.md](pdf-translate/SKILL.md) 和 [任务格式](pdf-translate/references/job-format.md)。默认输出为左右并排的双语版；如需纯译文，请明确要求纯译文，或在 `prepare` 时指定 `--output-mode translated`。

## 测试

在已安装本 Skill 运行依赖的 Python 环境中运行：

```sh
python tests/check-side-by-side.py
python tests/check-default-mode.py
```

测试使用自制 PDF 检查左右顺序、页数、页面尺寸和预览。仓库不包含用户论文、译文、缓存或模型文件。
