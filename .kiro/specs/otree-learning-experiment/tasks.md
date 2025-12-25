# Implementation Plan

- [x] 1. oTreeアプリケーションの基本構造を作成する





  - `otree startapp online_learning`コマンドを実行してアプリケーションを作成
  - 生成されたファイル構造を確認
  - _Requirements: 6.1, 5.1_

- [x] 2. `__init__.py`にモデルとページクラスの基本構造を実装する







  - [x] 2.1 Constants、Subsession、Group、Playerクラスの基本定義を作成




    - oTreeの基本クラスをインポート
    - Constantsクラスに基本設定を定義（NAME_IN_URL、PLAYERS_PER_GROUP、NUM_ROUNDS）

    - Subsession、Groupクラスは最小限の定義
    - _Requirements: 5.1, 6.2, 6.4_
  
  - [x] 2.2 Playerモデルに全てのデータフィールドを定義




    - 動画視聴時刻フィールド（video_start_time、video_end_time、video_duration_seconds）
    - 小テスト回答フィールド（quiz_answer_1、quiz_answer_2、quiz_answer_3）
    - 小テスト得点フィールド（quiz_score）
    - 各フィールドにlabelを設定してCSV出力時の列名を明確化
    - _Requirements: 1.4, 2.3, 4.1, 4.2_

- [ ] 3. 4つのページクラスを実装する




  - [x] 3.1 IntroPageクラスを実装


    - 実験説明を表示する基本的なPageクラスを作成
    - vars_for_templateメソッドで説明文を渡す
    - _Requirements: 5.1, 6.2, 6.4_
  


  - [x] 3.2 VideoPageクラスを実装

    - 動画ファイルのパスをテンプレートに渡すvars_for_templateメソッド
    - before_next_pageメソッドで動画視聴終了時刻と視聴時間を記録
    - _Requirements: 1.1, 1.2, 1.4, 6.2, 6.4_
  
  - [x] 3.3 QuizPageクラスを実装


    - form_modelとform_fieldsを定義して小テスト回答フィールドを指定
    - 小テストの問題データ（QUIZ_QUESTIONS）を定義
    - vars_for_templateメソッドで問題と選択肢をテンプレートに渡す
    - _Requirements: 2.1, 2.2, 2.3, 3.1, 3.2, 6.2, 6.4_
  
  - [x] 3.4 ThanksPageクラスを実装


    - 実験終了の感謝メッセージを表示する基本的なPageクラスを作成
    - _Requirements: 5.1, 6.2, 6.4_
  
  - [x] 3.5 page_sequenceを定義

    - [IntroPage, VideoPage, QuizPage, ThanksPage]の順序で定義
    - _Requirements: 1.1, 2.1, 5.1_



- [x] 4. HTMLテンプレートを作成する





  - [x] 4.1 IntroPage.htmlを作成


    - oTreeの基本テンプレート構造を使用
    - 実験の説明文を表示
    - 次へ進むボタンを配置
    - _Requirements: 5.1_
  
  - [x] 4.2 VideoPage.htmlを作成


    - HTML5のvideoタグで動画を埋め込み
    - 動画視聴開始時刻を記録するJavaScriptを実装
    - 次へ進むボタンを配置
    - _Requirements: 1.2, 1.3, 1.4_
  
  - [x] 4.3 QuizPage.htmlを作成


    - 問題と選択肢をループで表示
    - ラジオボタンで選択肢を表示
    - フォーム送信ボタンを配置
    - _Requirements: 2.2, 2.4, 3.2_
  
  - [x] 4.4 ThanksPage.htmlを作成


    - 感謝メッセージを表示
    - 実験終了を明示
    - _Requirements: 5.1_

- [x] 5. 静的ファイル用のディレクトリ構造を作成する





  - `_static/online_learning/videos/`ディレクトリを作成
  - サンプル動画ファイルを配置（または配置方法をドキュメント化）
  - _Requirements: 1.2_

- [x] 6. settings.pyにアプリケーションを登録する





  - SESSION_CONFIGSにonline_learningアプリを追加
  - 適切な設定（name、display_name、num_demo_participants）を定義
  - _Requirements: 5.1, 5.2_

- [ ]* 7. 動作確認とデータエクスポートのテスト
  - `otree devserver`でローカルサーバーを起動
  - 実験フローを最初から最後まで実行
  - 管理画面からCSVデータをエクスポートして全てのフィールドが記録されているか確認
  - _Requirements: 4.3_
