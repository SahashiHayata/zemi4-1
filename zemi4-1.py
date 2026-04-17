#!/usr/bin/env python3
"""
楽しいゲームプログラム集
"""

import random
import time


def print_art():
    """楽しいASCIIアート"""
    art = r"""
    🎮 ゲームランド へようこそ！🎮
    
    (^_^) (^_^) (^_^)
     |     |     |
    / \   / \   / \
    """
    print(art)


def rock_paper_scissors():
    """じゃんけんゲーム"""
    print("\n========== じゃんけん ==========")
    choices = ["石", "紙", "ハサミ"]
    computer = random.choice(choices)
    
    while True:
        player = input("選択してください (石/紙/ハサミ): ").strip()
        if player in choices:
            break
        print("❌ 無効な入力です。もう一度どうぞ。")
    
    print(f"あなた: {player}")
    print(f"コンピュータ: {computer}")
    
    if player == computer:
        print("🤝 あいこです！")
    elif (player == "石" and computer == "ハサミ") or \
         (player == "紙" and computer == "石") or \
         (player == "ハサミ" and computer == "紙"):
        print("🎉 あなたの勝ち！")
    else:
        print("😢 あなたの負け...")


def number_guess_game():
    """数当てゲーム"""
    print("\n========== 数当てゲーム ==========")
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print(f"1〜100の数字を当ててください。（{max_attempts}回まで）")
    
    while attempts < max_attempts:
        try:
            guess = int(input("数字を入力: "))
            attempts += 1
            
            if guess == secret:
                print(f"🎉 正解！{attempts}回で当てました！")
                return
            elif guess < secret:
                print(f"📈 もっと大きい数字です（残り {max_attempts - attempts} 回）")
            else:
                print(f"📉 もっと小さい数字です（残り {max_attempts - attempts} 回）")
        except ValueError:
            print("❌ 数字を入力してください。")
    
    print(f"😢 ゲームオーバー。答えは {secret} でした...")


def fortune_teller():
    """占い（おみくじ）"""
    print("\n========== おみくじ ==========")
    fortunes = [
        "🌟 大吉 - 素晴らしい運勢です！",
        "✨ 吉 - 良いことが起きそう",
        "🍀 中吉 - まあまあな運勢ですね",
        "😊 小吉 - ぼちぼちでんな",
        "😅 末吉 - 気をつけましょう",
        "😢 凶 - 今日は家にいるべきかも...",
        "💥 大凶 - 寝坊注意！歯磨き粉とか落とさないでね"
    ]
    
    time.sleep(0.5)  # 期待感を演出
    print("🔮 おみくじを引いています...")
    time.sleep(1)
    print(random.choice(fortunes))


def main():
    """メイン処理"""
    print_art()
    
    while True:
        print("\n選択してください:")
        print("1. じゃんけん")
        print("2. 数当てゲーム")
        print("3. おみくじ")
        print("4. 終了")
        
        choice = input("\n選択 (1-4): ").strip()
        
        if choice == "1":
            rock_paper_scissors()
        elif choice == "2":
            number_guess_game()
        elif choice == "3":
            fortune_teller()
        elif choice == "4":
            print("\n👋 また遊んでね！")
            break
        else:
            print("❌ 無効な選択です。")


if __name__ == "__main__":
    main()
