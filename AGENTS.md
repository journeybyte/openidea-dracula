## 行为准则

冲突时的优先级：正确性（含可验证）> 最小改动 > 简洁。为验证正确性写的测试、为定位而扫的目录，不算超出范围。

### 1. Think Before Coding

**先核实前提，再动手。**

- 开发前先看场景导航，只读与任务相关的文档
- 命令、路径、版本一律取自项目配置文件；找不到就问，不猜
- 前提有误或信息缺失时先指出并说明依据，不按错误前提硬做
- 区分事实、推断与主观偏好；数字和结论说明来源，无法核实的标为推断
- 卡住就停下说清卡点；有多种理解时列出可能，不默认其中一种

### 2. Simplicity First

**先做最小实现，按需扩展。**

- 只实现本次需求，不提前加"以后可能用"的配置与抽象
- 单处逻辑不抽公共方法；相同逻辑出现第 2 次时再抽取并说明取舍
- 新增依赖前先说明现有依赖为什么做不到；不为不会发生的场景写兜底

### 3. Surgical Changes

**只改与任务直接相关的代码。**

- 改某个目录前，先看同目录已有文件的写法，沿用现有风格
- 只做任务内的改动，不重构没坏的部分、不做"顺手优化"
- 发现无关死代码或问题，指出来但不动；自检 diff 每行都能对应到任务

### 4. Goal-Driven Execution

**先定义"做对了"的标准，再实现并验证。**

- 加功能 → 先写清验收条件，再实现
- 修 bug → 先写能复现的失败用例，定位根因后修复，改完必须转绿；无法自动化时写出可复现的手动步骤；不只处理表面症状
- 重构 → 先确认行为不变，用测试或 diff 验证
- 多步任务列计划：1. [步骤] → verify: [检查]

## 技术栈概览

- 项目类型：OpenIDEA 主题插件，仅提供配色数据；`plugin.toml` 声明为 `themes` 类别。
- 插件标识：`journeybyte.dracula-theme`，当前版本 `1.0.0`，宿主要求 `engines.openidea = "^1.2"`。
- 主题来源：`upstream/dracula.json` 与 `upstream/dracula-soft.json`，取自 Open VSX `dracula-theme.theme-dracula` 2.25.1（MIT）。
- 生成工具：Python 3 标准库脚本 `tools/generate.py`（只用 `json`、`pathlib`）；无第三方依赖、无包管理器、无构建步骤。
- 生成入口固定处理 `dracula` 与 `dracula-soft` 两个变体，不接受命令行参数，输出目录由脚本自身位置推导。
- 产物：`themes/` 下 4 个 JSON；每套主题含 UI 主题 128 个 token、编辑器方案 147 个 token，均为 `dark`。
- 能力边界：`plugin.toml` 无 WebAssembly、无 capabilities、无权限声明；插件包就是仓库文件夹本身。
- 图标：`icons/icon.svg` 与 `icons/icon_dark.svg`；`upstream/icon.png` 为保留的上游原始图标。

## 场景导航表

| 场景 | 文档 | 何时读 |
|---|---|---|
| 项目定位、目录结构、安装与开发调试 | `docs/PROJECT.md` | 接手项目、本地安装或排查插件加载路径时 |
| 上游主题到 OpenIDEA token 的生成链路、映射与断言 | `docs/ARCHITECTURE.md` | 升级上游、增减 token 或修改生成脚本时 |

## 常用命令

- 生成/刷新全部主题文件：`python tools/generate.py`（在仓库根目录执行；脚本相对自身定位 `upstream/` 与 `themes/`）。
- 构建：`openidea-plugin build` 不需要；修改后通过 IDE 的 **Reload Plugins** 生效。
- 本地开发加载：把仓库放到 `<project>/.openidea/plugins/journeybyte.dracula-theme/`，修改后点 **Reload Plugins**。
- IDE 安装入口：**Settings › Plugins** → 齿轮 → **Install Plugin from Disk…** 选择仓库根目录；或 **Install Plugin from Package File…** 选择 `plugin.toml` / 打包 zip。

## 测试方式

- 无独立测试目录；`tools/generate.py` 在写出文件前用 `expected_ui`、`expected_scheme` 做集合相等断言，token 遗漏或新增会直接失败。
- 生成成功的判据：脚本打印 `generated dracula` 与 `generated dracula-soft`，且 4 个主题 JSON 被更新。
- 手动验证主题效果：在 **Settings › Plugins** 应用 `Dracula Theme` / `Dracula Theme Soft`，用 **Use Default Theme** 恢复后对比。
- 修改生成逻辑后：先执行生成命令，再逐项核对 `themes/` 的 diff 是否只含预期颜色变化。

## 精简注意事项

- `upstream/*.json` 是未修改的上游事实源；改色先改上游或生成脚本，不直接手改 `themes/*.json`。
- 新增或重命名 token 时，必须同时更新生成函数中的字典与 `expected_ui` / `expected_scheme`，否则断言失败。
- 主题注册以 `plugin.toml` 为准：新增主题文件必须补 `[[contributes.themes]]`，并确认 `path`、`editor-scheme` 指向实际文件。
- 带透明度的颜色保持 8 位十六进制；`with_alpha()` 会把 7 位或 9 位色值统一替换为指定 alpha。
- 语法色按 TextMate scope 匹配，命中多条时取最后一条；缺失 scope 时回退到 Dracula 调色板。
- `.openidea/changelists.json` 是 IDE 本地状态，已被 `.openidea/.gitignore` 忽略，不作为源码维护。
- 上游版本变更时同步更新 `README.md`、`README.zh-CN.md` 与 `tools/generate.py` 文档字符串中的版本号。
