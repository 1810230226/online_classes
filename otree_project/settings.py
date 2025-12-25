from os import environ

# PostgreSQL データベース設定（エラーのため一時的にコメントアウト）
environ['DATABASE_URL'] = 'postgres://postgres:Yama2139213/@localhost/otree'
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'onlineexperiment'
DEBUG = False


SESSION_CONFIGS = [
    # 統制群
    dict(
        name='control',
        display_name='統制群（Video_EX1 + 資料あり）',
        app_sequence=['online_learning'],
        num_demo_participants=1,
        video_file='Video_EX1.mp4',
        pdf_file='pdfs_EX1.pdf',
        show_pdf_button=True,
    ),
    # 実験群1
    dict(
        name='treatment1',
        display_name='実験群1（Video_EX1 + 資料なし）',
        app_sequence=['online_learning'],
        num_demo_participants=1,
        video_file='Video_EX1.mp4',
        pdf_file=None,
        show_pdf_button=False,
    ),
    # 実験群2
    dict(
        name='treatment2',
        display_name='実験群2（Video_EX2 + 資料なし）',
        app_sequence=['online_learning'],
        num_demo_participants=1,
        video_file='Video_EX2.mp4',
        pdf_file=None,
        show_pdf_button=False,
    ),
    # 実験群3
    dict(
        name='treatment3',
        display_name='実験群3（Video_EX3 + 資料なし）',
        app_sequence=['online_learning'],
        num_demo_participants=1,
        video_file='Video_EX3.mp4',
        pdf_file=None,
        show_pdf_button=False,
    ),
    # 実験群4
    dict(
        name='treatment4',
        display_name='実験群4（Video_EX4 + 資料あり）',
        app_sequence=['online_learning'],
        num_demo_participants=1,
        video_file='Video_EX4.mp4',
        pdf_file='pdfs_EX1.pdf',
        show_pdf_button=True,
    ),
    # 実験群5
    dict(
        name='treatment5',
        display_name='実験群5（Video_EX3 + 資料pdfs_EX2）',
        app_sequence=['online_learning'],
        num_demo_participants=1,
        video_file='Video_EX4.mp4',
        pdf_file='pdfs_EX2.pdf',
        show_pdf_button=True,
    ),
    # 実験群6
    dict(
        name='treatment6',
        display_name='実験群6（Video_EX3 + 資料なし）',
        app_sequence=['online_learning'],
        num_demo_participants=1,
        video_file='Video_EX4.mp4',
        pdf_file=None,
        show_pdf_button=False,
    ),
]

# if you set a property in SESSION_CONFIG_DEFAULTS, it will be inherited by all configs
# in SESSION_CONFIGS, except those that explicitly override it.
# the session config can be accessed from methods in your apps as self.session.config,
# e.g. self.session.config['participation_fee']

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00, participation_fee=0.00, doc=""
)

PARTICIPANT_FIELDS = []
SESSION_FIELDS = []

# ISO-639 code
# for example: de, fr, ja, ko, zh-hans
LANGUAGE_CODE = 'en'

# e.g. EUR, GBP, CNY, JPY
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = True

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'onlineexperiment'  # 本番用パスワードに変更してください

DEMO_PAGE_INTRO_HTML = """ """

SECRET_KEY = '4409895932625'
