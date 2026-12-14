# kuri-osewa 作業メモ

スマホ用の個人PWA。GitHub Pages（main のルート）で公開：https://to5033shio-a11y.github.io/kuri-osewa/
返事はすべて日本語で。

## 構成
- `index.html` … パスワード画面。`payload.bin` を復号して中身を表示する（AES-GCM、PBKDF2-SHA256 31万回）
- `payload.bin` … アプリ本体（HTML/CSS/JS）と絵（webp 25枚）を暗号化したもの
- `src/` … 復号した本体と絵。**git に入れない**（.gitignore 済み）
- `sw.js` … Service Worker。**更新のたびに CACHE の番号を上げる**
- `tools/build.py` / `tools/unlock.py` … 暗号化 / 復号
- データはスマホの localStorage（キー `kurimanju-care-v1`）。同期が必要になったら Firebase（Firestore＋メール/パスワード）

## 改修の手順
1. パスワードをユーザーに聞く（どこにも保存しない・commit しない）
2. `python tools/unlock.py <パスワード>` で src/ に戻す
3. `src/index.html` を直す（絵は JS で `__S[名前]` として参照）
4. `python tools/build.py <パスワード>`（salt は使い回すので、スマホに記憶された鍵はそのまま使える）
5. `sw.js` の CACHE 番号を上げる
6. `python -m http.server` で確認 → commit → push → 公開URLで反映を確認

## 今後の計画（フェーズ制・指示書より）
- フェーズ2 素材 → 3 メイン画面 → 4 育成 → 5 コレクション・日記 → 6 スマホ対応 → 7 動作確認
- フェーズ4で入れること：ねむけ・満足度、おやつ・あそぶ・はなしかける・なでる、反応のバリエーション、
  お酒は続けるほど効きにくく、自動で生活、閉じている間の日記、数値が下がりすぎない、
  **食べ物と飲み物の組み合わせ（ペアリング）で反応が変わる**

## フェーズ6（スマホ対応）メモ
- 画面の高さ別CSS: ≤800px / ≤680px / ≤600px、幅 ≤374px は文字を詰める。320×568〜430×932 で1画面に収まることを確認済み（横向きはスクロール）。
- データ保護: 1日1回 localStorage `kurimanju-care-v1-bak` に自動ひかえ。本体が壊れていたらひかえから復旧。navigator.storage.persist() も呼ぶ。
- バックアップ: くわしく → そのほか → データを書き出す（JSON）／読みこむ（確認してから入れかえ）。
- 連打ガード: 同じ操作は1.3秒（ねかせるは0.8秒）、別の操作でも0.35秒以内は無視。メニューを開く操作は対象外。
- light-dark() は使わず、prefers-color-scheme の @media で切りかえ（古いiOS対策）。

## フェーズ7（動作確認）メモ
- 総合テスト: `KURI_PW='…' node tools/test_all.js`（http.server 8765 を先に起動）。指示書の9項目＋α で57件。
- 画面下の説明（#mood）は、自分でしている行動（お茶・新聞・夕やけ…）を約9秒表示してから通常の気分表示に戻る（DOING / doing）。
- 夕方は「夕やけをながめる」、晴れた夜は「星をながめる」、夕方・夜もスマホを見る。こうどう図鑑は27種。
- からの器（ユーザー決定）: どのお酒でも器が残る。S.cans＝数、S.uts＝種類の並び（beer=ジョッキ, chu=缶, hb=グラス, sake=とっくり）。自分で晩酌したときもジョッキが残る。画面は左はしが切れるので x=48 から2段で最大8こ。

## タイトルと表情（2026-12-14）
- タイトルは「くりまんじゅうといっしょ」（ホーム画面の短い名前は「くりまんじゅう」のまま）。
- ふだんの顔は2枚目のシート（ユーザー提供、目がぱっちり）に差しかえ。半目は よっぱらい(slump)・二日酔い(table)・くたびれ(flat) など場面に合うものだけ残す。新聞(paper)・スマホ(phone)・カバン(bag)・ジョッキ(beer)・のぞき(peek)・ムッ(angry)・ちびちび(sidecup) は新しい絵がないので旧シートのまま。
- 表情は37種。新しく足したもの: side よこむき / hm ん？ / umai うまい… / suya うとうと / hoo はぁ… / jii じー… / biku ビクッ / mogu もぐもぐ / kaa カーッ / puhaa ぷはぁ〜 / shaka シャカシャカ / ofuro いいおゆ（おふろ中は y=44 に上げる）。
- 表情を足す手順: ①背景を透明にして切りぬく ②`python3 tools/fit_sprite.py 切りぬき.png src/sprites/名前.webp` ③src/index.html の OK と EXL（図鑑）に名前を足し、使う場面（SPR・IDLE・seq の e:）に入れる ④build → テスト。アーティファクトは art/sprites にもコピー。
