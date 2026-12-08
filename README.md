# PDF Translate

[简体中文](#简体中文) · [English](#english)

## 简体中文

### 双语翻译与 Zotero 归档

面向 Codex 等支持本地文件和 Python 的 Agent 的 PDF 翻译 Skill。当前聊天模型分批翻译，脚本负责提取、记录、排版和校验；无需配置外部翻译 API 或密钥。

可选的文献整理 Skill 支持定位可获取的原文、复用 Zotero 条目，以及把原文和经校验的译文作为附件归档。

### 来源与改动

本项目基于 [AIKONG2024/paper-translate-agent-skill](https://github.com/AIKONG2024/paper-translate-agent-skill) 的 `pdf-translate` Skill，保留原作者及 [MIT 许可](LICENSE)。依赖 PDFMathTranslate / pdf2zh；其许可及第三方说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

与上游原版相比：

- 双语模式从原文页与译文页交替，改为每页左侧原文、右侧译文，方便逐页对照。
- 更新双语 PDF 的页面数量、尺寸和预览校验，并预览译文半页；保留纯译文模式。
- 加入合成 PDF 的并排布局测试和下面的原创示意图。示意图是自制样例，不是论文翻译质量的展示。

原版的分批翻译、断点续传、输出验证和模型不调用外部翻译服务的工作流程继续保留。排版依赖文本型 PDF；扫描件需先 OCR，复杂排版和译文准确性仍需人工检查。

### 效果示意

以下图片由自制样例 PDF 经并排合成生成，左为原文、右为译文。

![双语对照示例一](docs/images/example-1.png)
![双语对照示例二](docs/images/example-2.png)
![双语对照示例三](docs/images/example-3.png)

### 使用

将 `pdf-translate/` 放入 Agent 可发现的 skills 目录，然后请求 Agent 翻译本地 PDF，默认生成左右并排的双语对照。Agent 按 [SKILL.md](pdf-translate/SKILL.md) 完成批次翻译与校验。需要 Python 3.11 或 3.12、可读写的本地文件和运行 shell/Python 的能力；首次 setup 需要下载依赖和模型资源。

手动初始化示例（在仓库根目录执行）：

```sh
python3 pdf-translate/scripts/run.py doctor --json
python3 pdf-translate/scripts/run.py setup --json
python3 pdf-translate/scripts/run.py prepare --source /path/to/paper.pdf --job-dir jobs/example --source-lang en --target-lang zh --output-mode bilingual
```

`prepare` 后由当前聊天模型按 `next` / `submit` 批次翻译，再执行 `render` 和 `validate`；完整协议及恢复方式见 [SKILL.md](pdf-translate/SKILL.md) 和 [任务格式](pdf-translate/references/job-format.md)。默认输出为左右并排的双语版；如需纯译文，请明确要求纯译文，或在 `prepare` 时指定 `--output-mode translated`。

#### Zotero 归档

需要下载或归档文献时，将 `literature-translate-organize/` 与 `pdf-translate/` 并列放在 Agent 可发现的 skills 目录。可请 Agent「将这篇论文译成中英对照，并将原文和译文归入 Zotero 的指定集合」，也可以只归档已有文件。

归档需要打开 Zotero。支持本地写入的版本可使用 Zotero 本机授权，其他情况可通过桌面界面添加存储副本。流程会核对论文版本、检查重复附件并验证入库结果，也支持按文库约定补录期刊影响因子。 [文献整理 Skill](literature-translate-organize/SKILL.md) · [Zotero 本地 API](https://www.zotero.org/support/dev/web_api/v3/local_api)

### 测试

在已安装本 Skill 运行依赖的 Python 环境中运行：

```sh
python tests/check-side-by-side.py
python tests/check-default-mode.py
```

测试使用自制 PDF 检查左右顺序、页数、页面尺寸和预览。仓库不包含用户论文、译文、缓存或模型文件。

## English

### Bilingual PDF translation and Zotero archiving

PDF Translate is a skill for Codex and other agents with local file and Python access. The current chat model translates in batches. The bundled scripts extract text, save progress, render pages, and validate the result. Translation requires no external API key.

The optional literature organization skill helps locate available source PDFs, reuse Zotero records, and attach the source and validated translation to the same item.

### Origins and changes

This project builds on the `pdf-translate` skill from [AIKONG2024/paper-translate-agent-skill](https://github.com/AIKONG2024/paper-translate-agent-skill) and retains its original attribution and [MIT license](LICENSE). See [third-party notices](THIRD_PARTY_NOTICES.md) for licensing information about PDFMathTranslate and other dependencies.

- Bilingual output puts the source on the left and the translation on the right of each page.
- Validation checks page count and dimensions and generates previews of the translated half. Translated-only output is also available.
- A synthetic PDF test checks the side-by-side layout.

The workflow supports batch translation, resuming saved jobs, and validating the final PDF. It expects a text-based PDF. Run OCR on scanned documents first and review complex layouts and translation accuracy.

### Examples

These synthetic pages illustrate the layout, with the source on the left and the translation on the right. [Research article example](docs/images/example-1.png) · [Methods example](docs/images/example-2.png) · [Findings example](docs/images/example-3.png)

### Usage

Place `pdf-translate/` in a skills directory discoverable by your agent, then ask it to translate a local PDF. The workflow requires Python 3.11 or 3.12, readable and writable local files, and access to a shell. The initial setup downloads dependencies and layout model assets. [PDF translation skill](pdf-translate/SKILL.md)

To initialize a job manually from the repository root, run:

```sh
python3 pdf-translate/scripts/run.py doctor --json
python3 pdf-translate/scripts/run.py setup --json
python3 pdf-translate/scripts/run.py prepare --source /path/to/paper.pdf --job-dir jobs/example --source-lang en --target-lang zh --output-mode bilingual
```

After `prepare`, the current chat model uses `next` and `submit` to translate batches, then runs `render` and `validate`. Output defaults to side-by-side bilingual pages. For translated-only output, ask for it directly or pass `--output-mode translated` at preparation. [Job format and recovery](pdf-translate/references/job-format.md)

#### Zotero archiving

Install `literature-translate-organize/` alongside `pdf-translate/` in the agent’s skills directory. Ask the agent to translate a paper and archive the source and validated translation in a named Zotero collection. You can also use the workflow to archive existing files.

Keep Zotero open. Versions that support local writes can use Zotero’s local authorization. The workflow can also use the desktop interface to add stored copies. It checks the paper version, looks for duplicate attachments, and verifies the saved files. It can record the journal impact factor when the library’s conventions call for it. [Literature organization skill](literature-translate-organize/SKILL.md) · [Zotero Local API](https://www.zotero.org/support/dev/web_api/v3/local_api)

### Tests

Run the checks in a Python environment with the skill’s dependencies installed:

```sh
python tests/check-side-by-side.py
python tests/check-default-mode.py
```

The tests use synthetic PDFs to check page order, count, dimensions, and previews. The repository excludes users’ papers, translations, caches, and model files.
