# Design Document

## Overview

本システムは、oTreeフレームワークを使用したオンライン学習実験プラットフォームです。統制群の基本的な実験フロー（動画視聴→小テスト）を実装し、シンプルで拡張可能な設計を採用します。全ての処理は単一の`__init__.py`ファイルに記述され、メンテナンスと理解が容易な構造となります。

## Architecture

### Application Structure

```
online_learning/
├── __init__.py          # 全ての処理ロジック（モデル、ページ、フォーム）
├── _static/
│   └── videos/          # 授業動画ファイル
└── _templates/
    └── online_learning/
        ├── IntroPage.html      # 実験説明ページ
        ├── VideoPage.html      # 動画視聴ページ
        ├── QuizPage.html       # 小テストページ
        └── ThanksPage.html     # 感謝ページ
```

### Page Flow

```mermaid
graph LR
    A[Start] --> B[IntroPage]
    B --> C[VideoPage]
    C --> D[QuizPage]
    D --> E[ThanksPage]
    E --> F[End]
```

参加者は以下の順序でページを進みます：
1. **IntroPage**: 実験の説明
2. **VideoPage**: 動画を視聴
3. **QuizPage**: 小テストに回答
4. **ThanksPage**: 実験終了の感謝メッセージ

## Components and Interfaces

### 1. Constants Class

oTreeの設定情報を定義します。

```python
class C(BaseConstants):
    NAME_IN_URL = 'online_learning'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
```

### 2. Player Model

参加者のデータを保存するモデルです。全てのフィールドは事前に定義され、CSV出力時に列として表示されます。

**Fields:**
- `video_start_time`: StringField - 動画視聴開始時刻
- `video_end_time`: StringField - 動画視聴終了時刻
- `video_duration_seconds`: IntegerField - 動画視聴時間（秒）
- `quiz_answer_1`: IntegerField - 小テスト問題1の回答（選択肢番号）
- `quiz_answer_2`: IntegerField - 小テスト問題2の回答（選択肢番号）
- `quiz_answer_3`: IntegerField - 小テスト問題3の回答（選択肢番号）
- `quiz_score`: IntegerField - 小テストの合計得点（オプション）

**Field Configuration:**
- 全てのフィールドに`label`を設定し、CSV出力時の列名を明確化
- 数値フィールドには`initial=0`を設定してデフォルト値を指定
- 時刻フィールドには`blank=True`を設定して初期状態を許可

### 3. IntroPage Class

実験の説明ページを表示します。

**Methods:**
- `vars_for_template()`: 実験の説明文をテンプレートに渡す

**Template Variables:**
- `instruction_text`: 実験の説明文

### 4. VideoPage Class

動画視聴ページを制御します。

**Methods:**
- `vars_for_template()`: 動画ファイルのパスをテンプレートに渡す
- `before_next_page()`: 動画視聴終了時刻を記録

**Template Variables:**
- `video_url`: 動画ファイルのパス

### 5. QuizPage Class

小テストページを制御します。

**Form Fields:**
- `quiz_answer_1`: 問題1の回答
- `quiz_answer_2`: 問題2の回答
- `quiz_answer_3`: 問題3の回答

**Methods:**
- `vars_for_template()`: 問題文と選択肢をテンプレートに渡す

**Template Variables:**
- `questions`: 問題のリスト（問題文、選択肢、フィールド名）

### 6. ThanksPage Class

実験終了の感謝メッセージを表示します。

**Methods:**
- なし（静的なページ）

**Template Variables:**
- なし（テンプレートに直接メッセージを記述）

### 7. Page Sequence

```python
page_sequence = [IntroPage, VideoPage, QuizPage, ThanksPage]
```

## Data Models

### Player Data Structure

全てのフィールドは事前に定義され、oTreeの標準データエクスポート機能でCSVファイルに出力されます。

| Field Name | Type | Label (CSV列名) | Description | Example |
|------------|------|----------------|-------------|---------|
| video_start_time | String | 動画開始時刻 | 動画視聴開始時刻 | "2025-11-12 10:30:15" |
| video_end_time | String | 動画終了時刻 | 動画視聴終了時刻 | "2025-11-12 10:35:20" |
| video_duration_seconds | Integer | 視聴時間(秒) | 動画視聴時間 | 305 |
| quiz_answer_1 | Integer | 問題1回答 | 問題1の回答 | 2 |
| quiz_answer_2 | Integer | 問題2回答 | 問題2の回答 | 1 |
| quiz_answer_3 | Integer | 問題3回答 | 問題3の回答 | 3 |
| quiz_score | Integer | 小テスト得点 | 合計得点 | 2 |

### CSV Export

oTreeの管理画面から「Data」→「Export」でCSVファイルをダウンロードできます。出力されるCSVには以下が含まれます：

- 参加者ID（oTree自動生成）
- セッションコード（oTree自動生成）
- 上記の全てのカスタムフィールド
- タイムスタンプ（oTree自動生成）

### Quiz Data Structure (Code-based)

小テストの問題は`__init__.py`内に辞書形式で定義します：

```python
QUIZ_QUESTIONS = [
    {
        'question': '問題文1',
        'choices': ['選択肢1', '選択肢2', '選択肢3', '選択肢4'],
        'field': 'quiz_answer_1'
    },
    {
        'question': '問題文2',
        'choices': ['選択肢1', '選択肢2', '選択肢3', '選択肢4'],
        'field': 'quiz_answer_2'
    },
    # ...
]
```

## Error Handling

### Video Loading Errors

- 動画ファイルが見つからない場合、テンプレートでエラーメッセージを表示
- 動画パスは相対パスで指定し、oTreeの静的ファイル配信機能を使用

### Form Validation

- oTreeの標準バリデーション機能を使用
- 全ての問題への回答を必須とする（`blank=False`）
- 無効な選択肢が送信された場合、oTreeが自動的にエラーを表示

### Time Recording

- JavaScriptのDate()オブジェクトを使用して時刻を記録
- タイムゾーンの問題を避けるため、ISO形式の文字列として保存

## Testing Strategy

### Manual Testing Checklist

1. **動画表示テスト**
   - 動画が正しく表示されるか
   - 動画が再生可能か
   - 次へ進むボタンが機能するか

2. **小テスト機能テスト**
   - 問題が正しく表示されるか
   - 選択肢が正しく表示されるか
   - 回答が保存されるか
   - 未回答の場合にエラーが表示されるか

3. **データ記録テスト**
   - 動画視聴時刻が記録されるか
   - 小テストの回答が記録されるか
   - データエクスポートが正常に動作するか

4. **ページ遷移テスト**
   - VideoPage → QuizPage の遷移が正常か
   - 戻るボタンの動作（必要に応じて無効化）

### Development Testing

- `otree devserver`を使用してローカル環境でテスト
- oTreeの管理画面でセッションを作成し、実験フローを確認
- データエクスポート機能でCSVファイルを出力し、データ構造を確認

## Implementation Notes

### Video File Management

- 動画ファイルは`_static/videos/`ディレクトリに配置
- ファイル名は`lesson_video.mp4`などのシンプルな名前を使用
- HTML5の`<video>`タグを使用して埋め込み

### Quiz Customization

- 問題数や内容を変更する場合、`QUIZ_QUESTIONS`リストを編集
- 対応するPlayerモデルのフィールドも追加/削除が必要
- 選択肢の数は問題ごとに異なっても問題なし

### Future Extensions

将来的な拡張を考慮した設計：
- 実験条件の追加（処置群の実装）
- 複数ラウンドの実験
- より複雑な問題形式（記述式、複数選択など）
- フィードバック機能の追加

これらの拡張は、現在の基本構造を維持しながら追加可能です。
