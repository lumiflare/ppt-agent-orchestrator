# クイックスタートガイド

## セットアップ

### 1. 環境変数の設定

`.env`ファイルを作成し、必要なAPI キーを設定：

```bash
cp .env.example .env
```

`.env`ファイルを編集して、少なくとも`ANTHROPIC_API_KEY`を設定してください：

```
ANTHROPIC_API_KEY=your_actual_api_key_here
```

### 2. 依存関係のインストール

```bash
# Python依存関係
pip install -r requirements.txt

# Node.js依存関係（オプション、HTMLプレビュー用）
npm install -g pptxgenjs playwright sharp
```

## 使い方

### 基本的な実行

```bash
python run.py --topic "AI技術の最新トレンド" --slides 10
```

### オプション付き実行

```bash
python run.py \
  --topic "クラウドコンピューティングの未来" \
  --slides 15 \
  --style modern \
  --output my_presentation.pptx
```

### 利用可能なオプション

- `--topic`: プレゼンテーションのトピック（必須）
- `--slides`: スライド数（デフォルト: 10）
- `--style`: デザインスタイル
  - `minimalist`: ミニマルデザイン
  - `modern`: モダンデザイン（デフォルト相当）
  - `professional`: プロフェッショナルデザイン
  - `creative`: クリエイティブデザイン
- `--output`: 出力ファイル名（オプション）

## ワークフロー

実行すると、以下の順序で処理が進みます：

1. **Research Agent**: Webでトピックを調査
2. **Content Organizer Agent**: 調査結果をプレゼンテーション構造に整理
3. **Design Skill**: HTML/CSSで美しいデザインを作成
4. **PPTX Skill**: 最終的なPowerPointファイルを生成

## 出力ファイル

実行後、`output/`ディレクトリに以下のファイルが生成されます：

```
output/
├── research/
│   └── [topic]_research.json          # 調査結果
├── design/
│   ├── [topic]_content.json           # 整理されたコンテンツ
│   └── [topic]_design.html            # HTMLデザインプレビュー
├── presentations/
│   └── [topic].pptx                   # 最終的なPowerPoint
└── workflow_summary.json              # ワークフロー概要
```

## トラブルシューティング

### API キーエラー

```
ValueError: ANTHROPIC_API_KEY is required
```

→ `.env`ファイルに`ANTHROPIC_API_KEY`を設定してください。

### Search API警告

```
⚠️  Warning: SEARCH_API_KEY not set. Using mock search data.
```

→ これは警告のみです。モックデータで動作しますが、実際の調査には Google Custom Search API キーの設定を推奨します。

### 依存関係エラー

```bash
pip install -r requirements.txt --upgrade
```

## サンプル実行

```bash
# 例1: AI技術についての10スライドプレゼンテーション
python run.py --topic "AI技術の最新トレンド"

# 例2: モダンスタイルの15スライドプレゼンテーション  
python run.py --topic "量子コンピューティング入門" --slides 15 --style modern

# 例3: カスタムファイル名で保存
python run.py --topic "SDGsとビジネス" --output sdgs_business.pptx
```

## ヒント

- **トピックは具体的に**: 「AI」よりも「生成AIの企業活用事例」のように具体的な方が良い結果になります
- **スライド数**: 10-15スライドが推奨。多すぎると情報が薄くなります
- **デザインスタイル**: トピックに合わせて選択
  - テクノロジー → `modern`
  - ビジネス → `professional`
  - 教育・創作 → `creative`
  - データ分析 → `minimalist`
