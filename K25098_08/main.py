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
    name = request.form.get("name", "").strip()
    if not name:
        name = "名無しさん"
    name_length = len(name)

    this_date = int(datetime.datetime.now().strftime("%Y%m%d"))
    birthday = int(request.form.get("birthday").replace("-", ""))

    result_table = [5, 2, 3, 1, 4]
    message_list = ["今日は無理をせず、ゆっくり過ごしましょう。",
                    "小さな幸せに気づける日です。",
                    "ちょっとした嬉しいことが起こるかも。",
                    "挑戦したいことがあれば、今日がチャンスです。",
                    "何をしてもうまくいく、絶好調の一日です。"]

    result_num = result_table[((this_date - birthday) * name_length) % 5]

    result_message = "{}さんの占い結果は...".format(name)
    message = message_list[result_num - 1]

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

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

    # 接待モード：未選択ならグー扱いにして、必ず負ける手を出す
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
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu)

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)