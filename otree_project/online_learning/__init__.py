from otree.api import *


doc = """
Your app description
"""


class C(BaseConstants):
    NAME_IN_URL = 'online_learning'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    # 参加者の基本情報
    education_level = models.StringField(
        label='現在の学歴',
        choices=['高校生', '大学生', '大学院生（修士）', '大学院生（博士）', '社会人'],
        widget=widgets.RadioSelect
    )
    school_deviation_value = models.IntegerField(
        label='最終学歴の偏差値',
        min=30,
        max=80
    )
    
    # 小テスト回答フィールド（10問）
    quiz_answer_1 = models.IntegerField(label='問題1回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_2 = models.IntegerField(label='問題2回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_3 = models.IntegerField(label='問題3回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_4 = models.IntegerField(label='問題4回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_5 = models.IntegerField(label='問題5回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_6 = models.IntegerField(label='問題6回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_7 = models.IntegerField(label='問題7回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_8 = models.IntegerField(label='問題8回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_9 = models.IntegerField(label='問題9回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    quiz_answer_10 = models.IntegerField(label='問題10回答', choices=[1, 2, 3, 4], widget=widgets.RadioSelect)
    
    # 小テスト得点フィールド
    quiz_score = models.IntegerField(label='小テスト得点', initial=0)
    
    # 授業アンケートフィールド
    survey_materials_visibility = models.IntegerField(
        label='教員の提示資料（パワーポイント等）や板書は見やすいですか',
        choices=[
            [1, '1. 全く見やすくない'],
            [2, '2. あまり見やすくない'],
            [3, '3. どちらともいえない'],
            [4, '4. やや見やすい'],
            [5, '5. 非常に見やすい']
        ],
        widget=widgets.RadioSelect
    )
    survey_understanding = models.IntegerField(
        label='各回の授業を振り返ってみて、どの程度理解できたと思いますか',
        choices=[
            [1, '1. 全く理解できなかった'],
            [2, '2. あまり理解できなかった'],
            [3, '3. どちらともいえない'],
            [4, '4. やや理解できた'],
            [5, '5. 非常によく理解できた']
        ],
        widget=widgets.RadioSelect
    )
    survey_quality = models.IntegerField(
        label='この授業は良い授業だと思いますか',
        choices=[
            [1, '1. 全くそう思わない'],
            [2, '2. あまりそう思わない'],
            [3, '3. どちらともいえない'],
            [4, '4. ややそう思う'],
            [5, '5. 非常にそう思う']
        ],
        widget=widgets.RadioSelect
    )
    survey_ai_usage = models.StringField(
        label='小テストを回答する際にAIを使いましたか（正直に回答してください）',
        choices=['はい', 'いいえ'],
        widget=widgets.RadioSelect
    )
    survey_free_comment = models.LongStringField(
        label='自由記述（授業に関するご意見・ご感想をお聞かせください）',
        blank=True
    )


# 小テストの問題データ（10問）
QUIZ_QUESTIONS = [
    {
        'question': 'Q1. LUX : ZEN の意味として正しいものを選びなさい。',
        'choices': ['光が減る', '光が増える', '光が増えない', '光が動揺する'],
        'field': 'quiz_answer_1',
        'correct_answer': 2  # B. 光が増える
    },
    {
        'question': 'Q2. VEM : KAI の意味として正しいものはどれか。',
        'choices': ['力が減る', '力が増える', '力が減らない', '力が揺れる'],
        'field': 'quiz_answer_2',
        'correct_answer': 1  # A. 力が減る
    },
    {
        'question': 'Q3. ZEN : LUX の意味として正しいものを選びなさい。',
        'choices': ['光が増える', '光が増えない', '光を増やせ！', '光が減る'],
        'field': 'quiz_answer_3',
        'correct_answer': 2  # B. 光が増えない
    },
    {
        'question': 'Q4. KAI : VEM の意味はどれか。',
        'choices': ['力が減る', '力が減らない', '力が増える', '力が揺れる'],
        'field': 'quiz_answer_4',
        'correct_answer': 2  # B. 力が減らない
    },
    {
        'question': 'Q5. LUX : ZEN // VEM : KAI の意味として最も適切なのは？',
        'choices': ['光が増えると同時に力が減る', '光が増え、力は減らない', '光が増え、その後力が減る', '力が減ると光も減る'],
        'field': 'quiz_answer_5',
        'correct_answer': 1  # A. 光が増えると同時に力が減る
    },
    {
        'question': 'Q6. LUX : UPA // VEM : ZEN の意味はどれか。',
        'choices': ['光が増え、力が増える', '光が不安定になり、同時に力が増える', '光が減ると同時に力が増えない', '光が力を増やす'],
        'field': 'quiz_answer_6',
        'correct_answer': 2  # B. 光がある。そして力が増える
    },
    {
        'question': 'Q7. MIA : ZEN の自然な訳として正しいものを選びなさい。',
        'choices': ['動揺する', '嬉しい', '悲しい', '気持ちが存在する'],
        'field': 'quiz_answer_7',
        'correct_answer': 2  # B. 嬉しい（気持ちが上向く）
    },
    {
        'question': 'Q8. MIA : KAI の自然な訳として最も適切なのはどれか。',
        'choices': ['悲しい', '嬉しい', '感情が減る', '落ち着く'],
        'field': 'quiz_answer_8',
        'correct_answer': 1  # A. 悲しい
    },
    {
        'question': 'Q9. LUX : ZEN // MIA : UPA の意味はどれか。',
        'choices': ['光が増えて嬉しくなる', '光が増えて動揺する', '光が動揺し、感情が増える', '光が増えないが、感情が不安定になる'],
        'field': 'quiz_answer_9',
        'correct_answer': 2  # B. 光が増えて動揺する
    },
    {
        'question': 'Q10. 次の文を正しく訳しなさい： ZEN : VEM // MIA : KAI',
        'choices': ['力が増えると同時に悲しくなる', '力が増えないと同時に悲しくなる', '力が増えないと同時に嬉しくなる', '力が増え、悲しくなる'],
        'field': 'quiz_answer_10',
        'correct_answer': 2  # B. 力が増えないと同時に悲しくなる
    }
]


# PAGES
class IntroPage(Page):
    form_model = 'player'
    form_fields = ['education_level', 'school_deviation_value']
    
    @staticmethod
    def vars_for_template(player):
        return dict(
            instruction_text="""
            本実験にご参加いただきありがとうございます。
            
            これから約5分間の授業動画を視聴していただき、その後、内容に関する小テストに回答していただきます。
            
            動画は最後まで視聴してください。視聴が完了すると、次のページへ進むことができます。
            
            まず、以下の質問にお答えください。
            """
        )


class VideoPage(Page):
    @staticmethod
    def vars_for_template(player):
        session = player.session
        
        return dict(
            video_url=f'online_learning/videos/{session.config["video_file"]}',
            pdf_url=f'online_learning/pdfs/{session.config["pdf_file"]}' if session.config.get('pdf_file') else None,
            show_pdf_button=session.config.get('show_pdf_button', False)
        )


class QuizPage(Page):
    form_model = 'player'
    form_fields = [
        'quiz_answer_1', 'quiz_answer_2', 'quiz_answer_3', 'quiz_answer_4', 'quiz_answer_5',
        'quiz_answer_6', 'quiz_answer_7', 'quiz_answer_8', 'quiz_answer_9', 'quiz_answer_10'
    ]
    
    @staticmethod
    def vars_for_template(player):
        # 問題データを整形してテンプレートに渡す
        questions_with_numbers = []
        for i, q in enumerate(QUIZ_QUESTIONS, 1):
            questions_with_numbers.append({
                'number': i,
                'question': q['question'],
                'choices': [(j, choice) for j, choice in enumerate(q['choices'], 1)],
                'field': q['field']
            })
        
        return dict(
            questions=questions_with_numbers
        )
    
    @staticmethod
    def before_next_page(player, timeout_happened):
        # 採点処理
        score = 0
        for q in QUIZ_QUESTIONS:
            field_name = q['field']
            player_answer = getattr(player, field_name)
            if player_answer == q['correct_answer']:
                score += 1
        
        player.quiz_score = score


class SurveyPage(Page):
    form_model = 'player'
    form_fields = [
        'survey_materials_visibility',
        'survey_understanding',
        'survey_quality',
        'survey_ai_usage',
        'survey_free_comment'
    ]


class ThanksPage(Page):
    pass


page_sequence = [IntroPage, VideoPage, QuizPage, SurveyPage, ThanksPage]
