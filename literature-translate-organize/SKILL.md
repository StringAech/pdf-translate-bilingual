---
name: literature-translate-organize
description: Find scholarly PDFs, translate or resume them with pdf-translate, and archive papers and validated translations in Zotero when requested. 适用于论文下载、双语翻译、续译和 Zotero 归档。
---

# 文献翻译与 Zotero 归档

按用户要求执行检索、下载、翻译或归档。只要求翻译时交付本地文件。用户要求写入 Zotero 时才修改文库。归档已有原文或已校验的译文时可直接进入归档步骤。

## 确认原文

- 从用户提供的 PDF、Zotero 附件或 DOI 开始。用 DOI 和题名核对论文，记录正式版或预印本。优先使用已有原文。需要下载时优先从出版社或开放存档获取可合法访问的正式版，使用其他版本时注明。
- 将下载文件保存在当前工作区。检查文件可打开、题名匹配、页数合理。需要翻译时还要确认正文可提取。无法获取原文时报告 DOI 和卡点，并继续处理可获取的其他论文。

## 翻译与校验

- 按 [pdf-translate](../pdf-translate/SKILL.md) 的流程逐篇新建或续做翻译任务。遵循所在项目的运行入口和目录约定。翻译阶段使用当前聊天模型。
- 检查原译预览及图表密集页。记录未翻译页和语言告警。只归档由 `validate` 发布，且 `validation.json` 标记为 `COMPLETED`、`structural_ok: true` 的 `final_pdf`。已有任务可直接使用满足这些条件的文件。

## Zotero 归档

1. **定位文库和集合。** 按用户指定的文库和完整集合路径查找，保留已有集合关系。用户委托分类时，按论文主要贡献选择已有集合。路径或归属不明确时确认目标，避免按同名集合猜测。
2. **复用父条目。** 优先按规范化 DOI 唯一匹配，并核对版本和题名。没有 DOI 时结合题名、作者、年份和版本。排除重复后再新建父条目。多条候选记录先查清，避免把附件挂到错误版本。
3. **核对并添加附件。** 在同一父条目下分别保存原文和译文的独立文件副本。核对已有附件的文件哈希，重复文件直接复用，标题相同但内容不同的版本用可区分的标题另存。译文仅覆盖部分页时在附件标题或说明中标注。仅按用户明确要求替换旧译本，并保留已有注释。
4. **回读验证。** 确认父条目、集合、子附件关系，以及文件可打开并与本地原始文件的哈希一致。遇到部分失败时记录已保存的条目和附件，重试前先回读，避免重复创建。交付时报告归档位置和仍未完成的步骤。

### Zotero 访问方式

- 优先使用 Zotero 本地 API。启动 Zotero，按官方说明在高级设置中允许本机应用通信，并用 `GET http://localhost:23119/api/` 检查服务。默认个人库可用 `/api/users/0`。其他文库使用核实后的库标识。Zotero 10 及以上的本地写入使用 Zotero 弹窗授予的本机凭据。按文档获取并发送服务器 ID，版本冲突时回读后重新判断。 [本地 API 与授权](https://www.zotero.org/support/dev/web_api/v3/local_api)
- 通过 API 添加文件时，创建带 `parentItem` 的 `imported_file` 子附件，按官方流程授权上传、发送文件并登记，再回读附件。遇到同一文件已经存在的响应时直接核验。将凭据保存在本机，避免写入日志或发布文件。 [写入请求](https://www.zotero.org/support/dev/web_api/v3/write_requests) · [本地文件上传](https://www.zotero.org/support/dev/web_api/v3/local_api#file_uploads)
- 若当前版本不支持本地写入，且用户已授权归档，可用 Zotero 桌面界面将 PDF 添加为父条目下的「存储副本」，然后核对。用户拒绝 Zotero 写入授权时停止写入。无法完成时交付本地文件并报告待归档项。 [Zotero 附件说明](https://www.zotero.org/support/attaching_files)

### 期刊影响因子（JIF）

- 正式期刊论文入库时可按用户或文库约定补录。按期刊名或 ISSN 核对 Clarivate JCR，或使用明确标注 JIF 与指标年份的出版社官方来源。用户指定年份时依该年核实，否则使用最近已发布且可核实的指标年份。
- 在父条目「其他（Extra）」单独写一行 `JIF <指标年份>（Clarivate JCR）= <数值>`。保留题名和已有字段内容。同年同值直接复用，有冲突先核对。预印本和查无可靠数值的条目留空。写入后回读并在交付中附上数值、年份和来源。

> $literature-translate-organize 把这篇 DOI 对应的论文译成中英对照，并将原文和通过校验的译文放到 Zotero 的「空间转录组 → 方法」。
