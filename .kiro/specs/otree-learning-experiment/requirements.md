# Requirements Document

## Introduction

本システムは、oTreeフレームワークを使用して、オンライン授業形態が学生の学習効果に与える影響を測定する行動経済学実験を実施するためのものです。初期バージョンでは統制群の基本的な実験フローを実装し、後続バージョンで追加の実験条件や機能を拡張できる設計とします。

## Glossary

- **oTree System**: oTreeフレームワークを使用して構築される実験システム全体
- **Participant**: 実験に参加する学生
- **Control Group**: 統制群。動画視聴後に小テストを受ける標準的な学習フロー
- **Video Page**: 授業動画を表示するページ
- **Quiz Page**: 小テストを表示し回答を収集するページ
- **Session**: 実験の1回の実施単位

## Requirements

### Requirement 1

**User Story:** 実験管理者として、参加者に5分程度の授業動画を視聴させたい。そうすることで、統制群の標準的な学習体験を提供できる。

#### Acceptance Criteria

1. WHEN Participant が実験セッションを開始する, THE oTree System SHALL Video Page を表示する
2. THE oTree System SHALL ローカルフォルダーに格納された動画ファイルを Video Page に埋め込んで表示する
3. WHEN Participant が動画の視聴を完了する, THE oTree System SHALL 次のページへ進むボタンを有効化する
4. THE oTree System SHALL 動画視聴開始時刻と終了時刻を記録する

### Requirement 2

**User Story:** 実験管理者として、動画視聴後に参加者へ小テストを実施したい。そうすることで、学習効果を測定できる。

#### Acceptance Criteria

1. WHEN Participant が Video Page から次へ進む, THE oTree System SHALL Quiz Page を表示する
2. THE oTree System SHALL 小テストの問題と選択肢を Quiz Page に表示する
3. WHEN Participant が全ての問題に回答する, THE oTree System SHALL 回答を保存する
4. THE oTree System SHALL 回答送信後に次のページへ進むことを許可する

### Requirement 3

**User Story:** 実験管理者として、小テストの内容を簡単に変更したい。そうすることで、異なる授業内容に対応できる。

#### Acceptance Criteria

1. THE oTree System SHALL 小テストの問題をPythonコード内に直接記述する形式で管理する
2. THE oTree System SHALL 複数の選択肢を持つ問題形式をサポートする
3. WHEN 実験管理者が問題内容を変更する, THE oTree System SHALL コードの編集のみで変更を反映できる

### Requirement 4

**User Story:** 実験管理者として、参加者の回答データを収集したい。そうすることで、学習効果を分析できる。

#### Acceptance Criteria

1. THE oTree System SHALL 各参加者の小テスト回答をデータベースに保存する
2. THE oTree System SHALL 動画視聴時間をデータベースに保存する
3. THE oTree System SHALL oTreeの標準データエクスポート機能を使用してデータを出力できる

### Requirement 5

**User Story:** 実験管理者として、シンプルな実験構造から始めたい。そうすることで、後から機能を追加しやすくなる。

#### Acceptance Criteria

1. THE oTree System SHALL 単一のアプリケーション構造で統制群の実験フローを実装する
2. THE oTree System SHALL 外部データベースを使用せずにoTreeの組み込みデータストレージを使用する
3. THE oTree System SHALL 将来的な実験条件の追加に対応できる拡張可能な設計とする

### Requirement 6

**User Story:** 実験管理者として、できるだけシンプルなファイル構成にしたい。そうすることで、大学教授による添削が容易になり、コードの理解と管理がしやすくなる。

#### Acceptance Criteria

1. THE oTree System SHALL `otree startapp online-learning` コマンドで作成されるアプリケーション構造を使用する
2. THE oTree System SHALL 全ての処理ロジックを `__init__.py` ファイル内に記述する
3. THE oTree System SHALL `models.py` や `pages.py` などの分割ファイルを使用しない
4. THE oTree System SHALL 単一ファイル内でモデル、ページクラス、フォームを定義する
