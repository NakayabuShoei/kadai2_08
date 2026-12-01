from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
import datetime

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    birthday_str = request.form.get("birthday", "").strip()
    name = request.form.get("name", "").strip()
    result_table = [5, 1, 3, 2, 4]
    message_list = ["入力不備で占えませんでした",
                    "今日は無理をせず、ゆっくり過ごしましょう。",
                    "小さな幸せに気づける日です。",
                    "ちょっとした嬉しいことが起こるかも。",
                    "挑戦したいことがあれば、今日がチャンスです。",
                    "何をしてもうまくいく、絶好調の一日です。",
                    ]
    
    try:
        birthday_date = datetime.datetime.strptime(birthday_str, "%Y-%m-%d")
    except ValueError:
        birthday_date = None
    
    if not name or not birthday_date:
        if not name:
            name = "名無しさん"
        result_num = 1
        message = message_list[0]

    else:
        name_length = len(name)
        birthday = int(birthday_date.strftime("%Y%m%d"))  
        this_date = int(datetime.datetime.now().strftime("%Y%m%d"))

        result_num = result_table[(abs(this_date - birthday) + name_length) % 5]   # birthday_date → birthday
        message = message_list[result_num]

    result_message = "{}さんの占い結果は...".format(name)

    return render_template('uranai_play.html',
                           result_num = result_num,
                           result_message = result_message,
                           message = message)

# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)

    # チェックONなら "on" が届き、OFFならキー自体が無い(None)
    settai_mode = request.form.get("settai_mode") is not None
    print("settai_mode:", settai_mode, "hand:", hand)

    # 勝利判定
    is_win = False

    cpu = random.choice(["rock", "scissor", "paper"])

    # 接待モード
    if settai_mode:
        if hand is None:
            hand = "rock"
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)