# PPT Agent Orchestrator

プレゼンテーション資料作成のための、Sub-AgentとSkillを活用したマルチエージェントシステム。

## アーキテクチャ

このシステムは、Claude の Sub-Agent 機能と Skill 機能を活用しています：

### Sub-Agents
1. **Research Agent (リサーチエージェント)**
   - Web調査を専門に行うエージェント
   - 検索エンジンAPIを活用して情報収集
   - 信頼性の高い情報源から構造化データを抽出

2. **Content Organizer Agent (資料整理エージェント)**
   - リサーチ結果をプレゼンテーションに適した形に整理
   - スライド構成の最適化
   - キーポイントの抽出と要約

### Skills
1. **Design Skill**
   - Anthropic公式の`frontend-design`スキルベース
   - HTML/CSS/Tailwind CSSでプレゼンテーションデザインを作成
   - モダンで印象的なビジュアルデザイン

2. **PPTX Skill**
   - Anthropic公式の`pptx`スキルベース
   - python-pptxを用いた効果的なPowerPoint生成
   - HTMLデザインからPPTXへの正確な変換

## プロジェクト構造

```
ppt-agent-orchestrator/
├── agents/
│   ├── research_agent/
│   │   ├── config.json
│   │   ├── system_prompt.md
│   │   └── agent.py
│   └── content_organizer_agent/
│       ├── config.json
│       ├── system_prompt.md
│       └── agent.py
├── skills/
│   ├── design_skill/
│   │   ├── SKILL.md
│   │   ├── skill_config.json
│   │   ├── templates/
│   │   └── design.py
│   └── pptx_skill/
│       ├── SKILL.md
│       ├── skill_config.json
│       ├── scripts/
│       └── pptx_generator.py
├── orchestrator/
│   ├── main.py
│   └── config.py
├── output/
│   ├── research/
│   ├── design/
│   └── presentations/
└── requirements.txt
```

## セットアップ

### 前提条件
- Python 3.8+
- Node.js 16+
- Anthropic API Key

### インストール

1. リポジトリをクローン
```bash
git clone <repository-url>
cd ppt-agent-orchestrator
```

2. Python依存関係のインストール
```bash
pip install -r requirements.txt
```

3. Node.js依存関係のインストール
```bash
npm install -g pptxgenjs playwright sharp
```

4. 環境変数の設定
```bash
cp .env.example .env
# .env ファイルを編集して API Key を設定
```

## 使用方法

### 基本的な使い方

```bash
python orchestrator/main.py --topic "AIの最新トレンド" --slides 10
```

### オプション
- `--topic`: プレゼンテーションのトピック（必須）
- `--slides`: スライド数（デフォルト: 10）
- `--style`: デザインスタイル（minimalist, modern, professional, creative）
- `--output`: 出力ディレクトリ（デフォルト: ./output/presentations）

### 出力

実行すると以下のファイルが生成されます：
- `output/research/<topic>_research.json` - リサーチ結果
- `output/design/<topic>_design.html` - HTMLデザインプレビュー
- `output/presentations/<topic>.pptx` - 最終的なPowerPointファイル

## ワークフロー

1. **リサーチフェーズ**: Research Agentがトピックについて調査
2. **整理フェーズ**: Content Organizer Agentがプレゼンテーション構造を作成
3. **デザインフェーズ**: Design Skillが視覚的に魅力的なHTMLデザインを生成
4. **生成フェーズ**: PPTX Skillが最終的なPowerPointファイルを作成

## 各エージェント・スキルの詳細

### Research Agent
- Web検索APIを使用して関連情報を収集
- 複数の情報源から信頼性の高いデータを抽出
- 構造化されたJSONフォーマットで結果を出力

### Content Organizer Agent
- リサーチ結果を分析してストーリーを構築
- スライドごとの内容を最適化
- 視覚的要素の配置を提案

### Design Skill
- Anthropic公式frontend-designスキルに基づく
- モダンでユニークなデザインを生成
- Tailwind CSSで洗練されたスタイリング

### PPTX Skill
- Anthropic公式pptxスキルに基づく
- HTMLデザインを正確にPowerPointに変換
- レイアウト、色、フォントを精密に再現
