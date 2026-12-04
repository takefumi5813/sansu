"""R32（立体図形(1) 円すい・角すい）の代表14問を教材化する（2026-12-04）。
- 問題文・答え・細分類・難易度は Notion 問題DB の R32（代表にした14問）。図は原本PDFの白紙面から切り抜いたもの（後期3 図版と同じ切り抜き）。
- 解き筋は教材（原本の N 解説 p.20〜27・H 解答一覧 p.43〜45・T 解答解説 p.59〜67）の考え方に合わせ、各ステップの数値を fractions で検算する。
  H には公式解説がないので、同じ解き方の N の解説に合わせた。答えは公式解答と一致。
- 入力：/home/claude/w/npages.json（Notion 登録データ）、/home/claude/w/ids.json（Notion ページID）、/home/claude/w/figs/*.png、/home/claude/w/figmap.json
- 出力：content/selected-r32-oneline.json、content/notion-classification.json（14行を追加）、dist/figs/r32/*.png、
  /home/claude/w/steps_md_r32.json（Notion に貼る段階解説の Markdown）
"""
import json, shutil, hashlib
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SRC = Path('/home/claude/w')
NP = json.loads((SRC/'npages.json').read_text())
IDS = json.loads((SRC/'ids.json').read_text())
FM = json.loads((SRC/'figmap.json').read_text())
PI = F(314, 100)
CM = {'cm': '1', 'センチメートル': '1', 'mm': '1/10', 'm': '100'}
CM2 = {'cm²': '1', 'cm2': '1', '平方センチメートル': '1'}
CM3 = {'cm³': '1', 'cm3': '1', '立方センチメートル': '1'}

def _n(v): v = F(v); return str(v.numerator), str(v.denominator)
def _mk(v, unit, dim, acc, label):
    n, d = _n(v); r = {'n': n, 'd': d, 'unit': unit, 'dimension': dim}
    if acc: r['acceptedUnits'] = acc
    if label: r['label'] = label
    return r
def length(v, label=None): return _mk(v, 'cm', 'length', CM, label)
def area(v, label=None): return _mk(v, 'cm²', 'area', CM2, label)
def vol(v, label=None): return _mk(v, 'cm³', 'volume', CM3, label)
def sc(v, unit='', label=None): return _mk(v, unit, 'scalar', {unit: '1'} if unit else None, label)
def st(title, body, eq, cp=None, check=True):
    assert check is True, (title, eq)
    s = {'title': title, 'body': body, 'equation': eq}
    if cp: s['checkpoint'] = {'prompt': cp[0], 'answer': sc(cp[1], cp[2] if len(cp) > 2 else '')}
    return s

ROWS = {x[0]: x for g in NP.values() for x in g}
P = {}
def add(code, uid, name, decision, ans, steps, domain, category='geometry'):
    P[code] = dict(u=dict(id=uid, name=name, definition=name, decision=decision), ans=ans, steps=steps, domain=domain, category=category)

# ---------- すい体の体積・表面積 ----------
add('R32N①-1', 'r32.pyramid.third_of_cube', '立方体を合同な四角すい3つに分ける：すい体は柱体の1/3', '同じ底面・同じ高さの柱体を3つに分けた1つ分。すい体の体積＝底面積×高さ×1/3',
    {'parts': [vol(9, '(1)'), sc(F(1, 3), '倍', '(2)')]},
    [st('立方体の体積', '1辺3cmの立方体の体積を出します。', '3×3×3＝27（cm³）', None, 3*3*3 == 27),
     st('(1) 1つ分', '合同な四角すい3つに分けたので、1つ分は立方体の3分の1です。', '27÷3＝9（cm³）', ('四角すい1つの体積は何cm³ですか。', 9, 'cm³'), F(27, 3) == 9),
     st('(2) 何倍か', '四角すい1つの体積を、立方体の体積でわります。', '9÷27＝1/3（倍）', None, F(9, 27) == F(1, 3)),
     st('公式にする', '四角すいの底面は1辺3cmの正方形、高さは3cmで、立方体と底面積・高さが同じです。だから、すい体の体積＝底面積×高さ×1/3 になります。', '3×3×3×1/3＝9（cm³）', None, F(3*3*3, 3) == 9)], '立体図形')

add('R32H①-3', 'r32.pyramid.square_surface', '正四角すいの体積と表面積（側面は二等辺三角形4つ）', '体積は底面積×高さ×1/3。表面積は底面＋合同な二等辺三角形4つ（三角形の高さは側面の高さを使う）',
    {'parts': [vol(1280, '(1)'), area(800, '(2)')]},
    [st('(1) 体積', '底面は1辺16cmの正方形、高さは15cmです。', '16×16×15×1/3＝1280（cm³）', ('(1)の答えは何cm³ですか。', 1280, 'cm³'), F(16*16*15, 3) == 1280),
     st('底面', '底面の正方形の面積です。', '16×16＝256（cm²）', None, 16*16 == 256),
     st('側面1枚', '側面は底辺16cm・高さ17cmの二等辺三角形です（高さは立体の高さ15cmではなく、側面の三角形の高さ17cmを使います）。', '16×17÷2＝136（cm²）', None, F(16*17, 2) == 136),
     st('側面4枚', '合同な二等辺三角形が4枚あります。', '136×4＝544（cm²）', None, 136*4 == 544),
     st('(2) 表面積', '底面と側面を合わせます。', '256＋544＝800（cm²）', None, 256+544 == 800)], '立体図形')

# ---------- 円すいの体積・表面積 ----------
add('R32H③-1', 'r32.cone.volume_surface', '円すいの体積と表面積（側面積＝母線×半径×3.14）', '体積は半径×半径×3.14×高さ×1/3。側面積は母線×底面の半径×3.14 で、表面積は底面を足す',
    {'parts': [vol(F(7536, 25), '(1)'), area(F(7536, 25), '(2)')]},
    [st('(1) 体積', '底面の半径6cm、高さ8cmの円すいです。3.14はまとめて最後にかけます。', '6×6×3.14×8×1/3＝96×3.14＝301.44（cm³）', ('(1)の答えは何cm³ですか。', F(7536, 25), 'cm³'), 6*6*PI*8/3 == 96*PI == F(7536, 25)),
     st('側面積', '円すいの側面積は「母線×底面の半径×3.14」で出せます。母線は10cmです（高さ8cmではありません）。', '10×6×3.14＝60×3.14', None, 10*6 == 60),
     st('底面積', '底面は半径6cmの円です。', '6×6×3.14＝36×3.14', None, 6*6 == 36),
     st('(2) 表面積', '側面と底面を合わせます。', '(60＋36)×3.14＝96×3.14＝301.44（cm²）', None, (60+36)*PI == F(7536, 25))], '立体図形')

add('R32H④-1', 'r32.cone.on_cylinder', '円柱の上に円すいを重ねた立体の体積・表面積', '体積は足す。表面は円すいの側面＋円柱の側面＋下の底面（重なった円は表面に出ない）',
    {'parts': [vol(18840, '(1)'), area(3768, '(2)')]},
    [st('円柱の体積', '底面の半径15cm、高さ24cmです。', '15×15×3.14×24＝5400×3.14', None, 15*15*24 == 5400),
     st('円すいの体積', '同じ底面で、高さ8cmの円すいです。', '15×15×3.14×8×1/3＝600×3.14', None, F(15*15*8, 3) == 600),
     st('(1) 体積', '2つを合わせます。', '(5400＋600)×3.14＝18840（cm³）', ('(1)の答えは何cm³ですか。', 18840, 'cm³'), 6000*PI == 18840),
     st('表面の分け方', '円柱の上の円は円すいの底面とくっついて見えなくなります。表面は「円すいの側面」「円柱の側面」「下の底面」の3つです。', '円すいの側面＋円柱の側面＋下の底面'),
     st('(2) 表面積', '円すいの側面は母線17cm×半径15cm×3.14、円柱の側面は直径30cm×3.14×高さ24cm です。', '(17×15＋30×24＋15×15)×3.14＝1200×3.14＝3768（cm²）', None, (17*15+30*24+15*15)*PI == 3768)], '立体図形')

add('R32H④-2', 'r32.cone.half_cut', '円すいを半分に切った立体の体積・表面積', '体積・曲面・底面は円すいの半分。表面積には切り口の三角形（底辺＝直径、高さ＝円すいの高さ）を足す',
    {'parts': [vol(F(2512, 5), '(1)'), area(434, '(2)')]},
    [st('もとの円すい', '底面の半径8cm、高さ15cmの円すいの体積です。', '8×8×3.14×15×1/3＝320×3.14', None, F(8*8*15, 3) == 320),
     st('(1) 体積', '半分に切ったので半分です。', '320×3.14÷2＝160×3.14＝502.4（cm³）', ('(1)の答えは何cm³ですか。', F(2512, 5), 'cm³'), 320*PI/2 == F(2512, 5)),
     st('曲面と底面', 'もとの円すいの側面（母線17cm）と底面を合わせて、半分にします。', '(17×8＋8×8)×3.14÷2＝100×3.14＝314（cm²）', None, (17*8+8*8)*PI/2 == 314),
     st('切り口', '切り口は、底辺が直径16cm、高さが15cmの三角形です。', '16×15÷2＝120（cm²）', None, F(16*15, 2) == 120),
     st('(2) 表面積', '曲面と底面の半分に、切り口を足します。', '314＋120＝434（cm²）', None, 314+120 == 434)], '立体図形')

# ---------- 角すい台・円すい台（相似） ----------
add('R32H④-4', 'r32.frustum.square_surface', '四角すい台の表面積：切り口の1辺は相似比、側面は台形4つ', '切り取った小さい四角すいともとの四角すいは相似。側面の高さの比で切り口の1辺を出し、側面は台形で計算する',
    {'parts': [area(504, '(1)'), area(480, '(2)')]},
    [st('(1) はじめの四角すい', '底面は1辺12cmの正方形、側面は底辺12cm・高さ5＋10＝15cmの二等辺三角形4つです。', '12×12＋12×15÷2×4＝144＋360＝504（cm²）', ('(1)の答えは何cm²ですか。', 504, 'cm²'), 144+F(12*15, 2)*4 == 504),
     st('相似比', '切り取った小さい四角すいと、はじめの四角すいは相似です。側面の高さの比が相似比です。', '5：(5＋10)＝1：3', None, F(5, 15) == F(1, 3)),
     st('切り口の正方形', '切り口の1辺は、底面の1辺の1/3です。', '12×1/3＝4（cm）', None, F(12, 3) == 4),
     st('側面の台形', '側面は上底4cm・下底12cm・高さ10cmの台形が4つです。', '(4＋12)×10÷2＝80（cm²）', None, F((4+12)*10, 2) == 80),
     st('(2) 表面積', '上の面・下の面・側面4つを合わせます。', '4×4＋12×12＋80×4＝16＋144＋320＝480（cm²）', None, 16+144+320 == 480)], '立体図形')

r, R_, h = F(6), F(15), F(20)
assert F(10)**2 == r**2 + 8**2 and F(25)**2 == R_**2 + h**2
add('R32H⑤-3', 'r32.frustum.cone_stack', '展開図の円すい＋円すい台＝大きい円すい：半径・高さ・表面積・体積', '小さい円すいと大きい円すいは相似。母線の比を高さの比に使い、表面積は大きい側面−小さい側面、体積は大−小',
    {'parts': [length(6, '(1)'), length(15, '(2)'), length(20, '(3)'), area(F(45216, 25), '(4)'), vol(F(110214, 25), '(5)')]},
    [st('(1) 上の面の半径', '展開図の円すいは母線10cm・中心角216°。中心角/360＝底面の半径/母線 です。', '10×216/360＝6（cm）', ('(1)の答えは何cmですか。', 6, 'cm'), 10*F(216, 360) == 6),
     st('(2) 下の面の半径', '大きい円すいの母線は10＋15＝25cm。中心角は同じ216°です。', '25×216/360＝15（cm）', None, 25*F(216, 360) == 15),
     st('(3) 高さ', '小さい円すいと大きい円すいの相似比は10：25＝2：5。円すい台の高さ12cmが 5−2＝3 にあたります。', '12÷3＝4、4×5＝20（cm）', ('(3)の答えは何cmですか。', 20, 'cm'), F(12, 3)*5 == 20),
     st('(4) 表面積', '上下の円と、側面（大きい円すいの側面−小さい円すいの側面）を合わせます。', '(6×6＋15×15＋25×15−10×6)×3.14＝576×3.14＝1808.64（cm²）', None, (36+225+375-60)*PI == F(45216, 25)),
     st('(5) 体積', '大きい円すい（高さ20cm）から、小さい円すい（高さ20−12＝8cm）を引きます。', '15×15×3.14×20×1/3−6×6×3.14×8×1/3＝(1500−96)×3.14＝4408.56（cm³）', None, (F(15*15*20, 3)-F(6*6*8, 3))*PI == F(110214, 25))], '立体図形')

# ---------- 円すいを転がす ----------
add('R32H⑥-3', 'r32.cone.rolling_mixed', '円すいを転がす（回転数が帯分数）：底面の半径・体積から高さ', '点線の円の半径＝母線。点線の円周＝底面の円周×回転数 なので、底面の半径＝母線÷回転数',
    {'parts': [length(9, '(1)'), length(40, '(2)')]},
    [st('母線', '円すいは頂点を中心に転がるので、点線の円の半径41cmが母線です。', '母線＝41cm'),
     st('回転数の式', '1周する間に、底面の円周が点線の円周の上を回転数の分だけ転がります。円周は半径に比例するので、底面の半径×回転数＝母線 です。', '底面の半径×4と5/9＝41'),
     st('(1) 底面の半径', '41を4と5/9（＝41/9）でわります。', '41÷41/9＝9（cm）', ('(1)の答えは何cmですか。', 9, 'cm'), F(41)/F(41, 9) == 9),
     st('体積を3.14でわる', '体積3391.2cm³を3.14でわっておくと、計算が楽になります。', '3391.2÷3.14＝1080', None, F(33912, 10)/PI == 1080),
     st('(2) 高さ', '9×9×高さ×1/3＝1080 です。', '27×高さ＝1080 → 高さ＝40（cm）', None, F(1080, 27) == 40 and 9*9*40/F(3) == 1080)], '立体図形')

# ---------- 図形の移動（R31 の復習） ----------
add('R32T⑤-2', 'r32.roll.circle_around_two_circles', '2つの円のまわりを円が転がる：中心は半径の和の弧、正三角形で中心角', '動く円の中心は、固定した円の中心から半径の和だけはなれた弧の上。3つの円の中心を結んだ正三角形から弧の中心角を出す',
    {'answer': length(F(1256, 25))},
    [st('中心の通り道', '斜線の円の中心は、固定した円の中心から3＋3＝6cmはなれたところを動きます。', '半径6cmの弧'),
     st('正三角形', '固定した2つの円の中心B・Cと、斜線の円がちょうど両方にふれたときの中心A・Dを結ぶと、1辺6cmの正三角形が2つできます。', '三角形ABC・BCD は正三角形'),
     st('弧の中心角', 'BやCのまわりで、正三角形2つ分の角をのぞいた部分が弧になります。', '360−60×2＝240（度）', ('弧1つの中心角は何度ですか。', 240, '度'), 360-60*2 == 240),
     st('長さ', '半径6cm・中心角240°の弧が2つです。', '6×2×3.14×240/360×2＝50.24（cm）', None, 12*PI*F(240, 360)*2 == F(1256, 25))], '図形の移動（転がり）')

L = 8*PI*F(90, 360)*2 + 8*PI*F(180, 360)
assert L == F(628, 25)
add('R32T⑤-3', 'r32.roll.semicircle', '半円を転がす：曲線部分が通る図形・中心の線', '半円は「直径のはしを中心に回る」と「弧が直線の上を転がる」をくり返す。弧が転がる間、中心は弧の長さだけまっすぐ進む',
    {'parts': [length(F(942, 25), '(1)周り'), area(F(1256, 25), '(1)面積'), length(F(628, 25), '(2)')]},
    [st('(1) ㋑→㋒の動き', '㋑では直径が直線に垂直に立っています。㋒まで、半円は直径の下のはし（直線との接点）を中心に90°回ります。', '下のはしを中心に90°回る'),
     st('(1) 周りの長さ', '曲線部分が通ってできる図形の周りは、㋑と㋒の半円の弧2つと、半径8cm（直径）・中心角90°の弧です。', '8×3.14×180/360×2＋16×3.14×90/360＝37.68（cm）', ('(1)の周りの長さは何cmですか。', F(942, 25), 'cm'), 8*PI/2*2 + 16*PI/4 == F(942, 25)),
     st('(1) 面積', '㋑の位置の半円を等積移動すると、半径8cm・中心角90°のおうぎ形になります。', '8×8×3.14×90/360＝50.24（cm²）', None, 64*PI/4 == F(1256, 25)),
     st('(2) 中心の動き', '㋐→㋒で、中心は ① はしを中心に90°（半径4cmの弧）② 弧が転がる間はまっすぐ ③ はしを中心に90°（半径4cmの弧）と動きます。まっすぐな部分の長さは、半円の弧の長さと同じです。', '弧2つ＋直線1本'),
     st('(2) 長さ', '半径4cm・中心角90°の弧2つと、半円の弧の長さです。', '8×3.14×90/360×2＋8×3.14×180/360＝25.12（cm）', None, L == F(628, 25))], '図形の移動（転がり）')

# ---------- 総合（T⑥） ----------
add('R32T⑥-1(3)', 'r32.train.tunnel_inside', '通過算：最後尾が入ってから先頭が出るまで＝トンネル−列車', '列車が「完全にかくれている」間に進む道のりはトンネル−列車。同じ速さなので時間は道のりに比例する',
    {'answer': sc(247, '秒')},
    [st('進む道のり（2000m）', '最後尾がトンネルに入ってから先頭が出るまでに、列車はトンネルの長さから列車の長さを引いた分だけ進みます。', '2000−200＝1800（m）', None, 2000-200 == 1800),
     st('進む道のり（4000m）', '長いトンネルでも同じように考えます。', '4000−200＝3800（m）', ('長いトンネルで進む道のりは何mですか。', 3800, 'm'), 4000-200 == 3800),
     st('道のりの比', '速さは同じなので、時間は道のりに比例します。', '1800：3800＝9：19', None, F(1800, 3800) == F(9, 19)),
     st('時間', '117秒を19/9倍します。', '117×19/9＝247（秒）', None, F(117*19, 9) == 247)], '通過算', 'oneline')

add('R32T⑥-1(4)', 'r32.profit.discount_loss', '売買損益：見込んだ利益＋赤字＝値引き額', '定価は原価＋見込んだ利益。値引きで利益がなくなり赤字になったので、値引き額＝見込んだ利益＋赤字',
    {'answer': sc(2700, '円')},
    [st('値引き額', '300円もうかるはずが60円の赤字になったので、値引きした額は300円と60円の合計です。', '300＋60＝360（円）', ('値引き額は何円ですか。', 360, '円'), 300+60 == 360),
     st('値引きの割合', '値引き額は定価の1割2分（0.12）です。', '定価×0.12＝360'),
     st('定価', '360を0.12でわります。', '360÷0.12＝3000（円）', None, F(360)/F(12, 100) == 3000),
     st('原価', '定価は原価に300円の利益を見込んだ値段です。', '3000−300＝2700（円）', None, 3000-300 == 2700)], '割合と比', 'oneline')

add('R32T⑥-1(5)', 'r32.similar.pyramid_sliver', '長方形を4つに分けた図の細長い四角形：ピラミッドの相似で辺を出す', '対角線と分け目の線でできるピラミッドの相似で横の長さを出し、その辺を底辺とする2つの三角形の高さの和で面積を出す',
    {'answer': area(7)},
    [st('相似を見つける', '三角形ABCと三角形AEFは、たての長さの比が(2＋4)：2＝3：1 の相似です。', '相似比 3：1', None, F(2+4, 2) == 3),
     st('EFの長さ', '横の長さ(3＋5)cmの1/3です。', '(3＋5)×1/3＝8/3（cm）', ('EFは何cmですか。', F(8, 3), 'cm'), F(3+5, 3) == F(8, 3)),
     st('DEの長さ', 'DEは5cmからEFを引いた長さです。', '5−8/3＝7/3（cm）', None, 5-F(8, 3) == F(7, 3)),
     st('面積', '斜線部分は、DEを共通の底辺とする2つの三角形に分けられます。高さの和はたての長さ2＋4＝6cmです。', '7/3×6÷2＝7（cm²）', None, F(7, 3)*6/2 == 7)], '相似・辺の比・面積比')

def inv(a): return sum(1 for i, j in combinations(range(len(a)), 2) if a[i] < a[j])
s3 = [1, 1, 2, 1, 2, 3, 1, 2, 3, 4, 1, 2, 3, 4, 5]
assert inv([1, 2, 3, 4, 5]) == 10 and inv(list(range(1, 19))) == 153 and inv(s3) == 70
add('R32T⑥-2', 'r32.cards.adjacent_swaps', 'となりどうしを入れかえる回数：自分より左にある小さいカードの枚数の合計', '大きいカードから順に左はしへ動かす。1枚動かす回数は、その左にある自分より小さいカードの枚数（同じ数どうしは入れかえない）',
    {'parts': [sc(10, '回', '(1)'), sc(153, '回', '(2)'), sc(70, '回', '(3)')]},
    [st('考え方', '大きいカードから順に、左はしへ1枚ずつ動かします。1回の操作で1つ左に進むので、動かす回数は「そのカードより左にある、自分より小さいカードの枚数」です。', '回数＝左にある小さいカードの枚数の合計'),
     st('(1)', '5は4枚、4は3枚、3は2枚、2は1枚の小さいカードをこえます。', '4＋3＋2＋1＝10（回）', ('(1)の答えは何回ですか。', 10, '回'), 4+3+2+1 == 10),
     st('(2)', '18は17枚、17は16枚、……、2は1枚をこえます。', '17＋16＋…＋1＝(17＋1)×17÷2＝153（回）', None, sum(range(1, 18)) == 153),
     st('(3)', '同じ数は入れかえなくてよいので、自分より小さいカードだけを数えます。5は14枚、4（2枚）は9枚と12枚、3（3枚）は5・7・9枚、2（4枚）は2・3・4・5枚です。', '14＋(9＋12)＋(5＋7＋9)＋(2＋3＋4＋5)＝70（回）', None, 14+21+21+14 == 70)], '場合の数', 'oneline')

REPS = ['R32N①-1', 'R32H①-3', 'R32H③-1', 'R32H④-1', 'R32H④-2', 'R32H④-4', 'R32H⑤-3', 'R32H⑥-3', 'R32T⑤-2', 'R32T⑤-3', 'R32T⑥-1(3)', 'R32T⑥-1(4)', 'R32T⑥-1(5)', 'R32T⑥-2']
assert list(P) == REPS, set(P) ^ set(REPS)

def fmt(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    d = v.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    if d == 1: return format(float(v), 'f').rstrip('0').rstrip('.')
    w, r = divmod(v.numerator, v.denominator)
    return f'{w}と{r}/{v.denominator}' if w else f'{r}/{v.denominator}'

def steps_md(ans, steps):
    out = ['## 段階解説（一問一答）', '', '<toggle>', '答えと解説', '', f"<b>答え：{ans}</b>", '']
    for i, s in enumerate(steps, 1):
        out += [f"### {i}. {s['title']}", '', s['body'], '', s['equation'], '']
        if 'checkpoint' in s:
            a = s['checkpoint']['answer']
            out += [f"途中確認：{s['checkpoint']['prompt']}", '', f"答え：{fmt(F(int(a['n']), int(a['d'])))}{a['unit']}", '']
    while out[-1] == '': out.pop()
    out.append('</toggle>')
    return '\n'.join(out)

problems, units, cls_rows, md = [], [], {}, {}
cls = json.loads((ROOT/'content/notion-classification.json').read_text())
for code, v in P.items():
    name, props, content = ROWS[code][:3]
    pid = IDS[code]
    sub = props['細分類'][0].split('/')[-1]
    rel = [x.split('/')[-1] for x in props.get('関連細分類', [])]
    steps = v['steps']
    for i, s in enumerate(steps): s['id'] = f's{i+1}'
    assert 4 <= len(steps) <= 8 and any('checkpoint' in s for s in steps), code
    diff = cls['subdivisions'][sub]['base'] + props['上乗せ']
    text = content.split('## 答え')[0].replace('## 問題', '').strip()
    k = code[3:]
    fig = FM.get(k)
    prob = {'id': code, 'unitId': v['u']['id'], 'category': v['category'], 'domain': v['domain'], 'text': text, 'sourceText': text,
            'source': {'title': code, 'url': 'https://app.notion.com/' + pid, 'notionPageId': pid,
                       'path': 'C:/Users/tsuzu/Dropbox/算数DB/原本/5年授業/5-32 立体図形(1)-円すい・角すい-.pdf',
                       'locator': f'5年No.32 {code}' + (f'（図は後期3 図版 p.{fig[0]} と同じ切り抜き）' if fig else ''),
                       'scopeUnits': ['R32'], 'databasePath': 'C:/Users/tsuzu/Dropbox/算数DB/本文/算数DB_通常授業_後期.md',
                       'verification': '2026-12-04 Claude作成。問題文・答えは Notion 問題DB（原本から全文）と一致し、答えは公式解答と一致。段階解説は教材の解説の解き方に即して作成し（H は解説がないので同じ型の N の解説に合わせた）、各ステップの式を Python（fractions）で検算。T⑥-2 は並べかえの最少回数を総当たりの組の数でも検算。',
                       'sourceAnswer': props['答え'], 'textOrigin': 'notion-problem-body-verbatim', 'difficultyProvenance': 'Notion細分類の基礎難度＋上乗せ。'},
            'answer': v['ans'].get('answer') or {'parts': v['ans']['parts']}, 'difficulty': diff, 'scopeUnits': ['R32'], 'homeStudy': code.startswith('R32H'), 'revision': 1,
            'explanation': {'steps': steps}}
    if fig:
        fname = f'figs/r32/{k}.png'
        (ROOT/'dist/figs/r32').mkdir(parents=True, exist_ok=True)
        shutil.copy(SRC/'figs'/f'{k}.png', ROOT/'dist'/fname)
        prob['figure'] = fname; prob['figureRequired'] = True
        prob['source']['figureSha256'] = hashlib.sha256((ROOT/'dist'/fname).read_bytes()).hexdigest()
    problems.append(prob)
    units.append({**v['u'], 'domain': v['domain'], 'representativeId': code, 'prerequisites': []})
    cls_rows[pid] = {'sub': sub, 'related': rel, 'difficulty': diff, 'rep': True, 'variant': False}
    md[code] = steps_md(props['答え'], steps)
links = [{'from': 'r32.pyramid.third_of_cube', 'to': 'r32.pyramid.square_surface', 'relation': 'extension', 'difference': '体積の1/3の意味から、正四角すいの体積と表面積へ。'},
         {'from': 'r32.cone.volume_surface', 'to': 'r32.cone.on_cylinder', 'relation': 'extension', 'difference': '円すい1つから、円柱と重ねた立体（見えなくなる面）へ。'},
         {'from': 'r32.cone.volume_surface', 'to': 'r32.cone.half_cut', 'relation': 'extension', 'difference': '円すい1つから、半分に切って切り口が加わる立体へ。'},
         {'from': 'r32.frustum.square_surface', 'to': 'r32.frustum.cone_stack', 'relation': 'extension', 'difference': '四角すい台の相似から、展開図の円すいと円すい台を組み合わせる形へ。'},
         {'from': 'r32.cone.volume_surface', 'to': 'r32.cone.rolling_mixed', 'relation': 'extension', 'difference': '円すいの体積から、転がした回転数で半径を出して高さを逆算する形へ。'}]
analysis = [{'kind': 'selection_basis', 'detail': 'Notion問題DBのR32で「代表」にした14問（細分類×難易度ごと）。H（家庭学習用）はNの数値替えなのでHを代表にし、同じマスに代表のないN①-1と、T（R31の復習）の応用問題・総合問題を加えた。計算マスターは同じ細分類×難易度にすでに代表があるので代表にしない。'},
            {'kind': 'difficulty', 'detail': 'DはNotionの難易度（細分類の基礎難度＋上乗せ）。'},
            {'kind': 'scope', 'detail': 'R32は12/4に履修。直近授業をR32にする。次回グノレブ（12/11、No.28〜31）の範囲はR28〜R31のまま（R32は入れない）。'}]
out = {'problems': problems, 'units': units, 'links': links, 'analysis': analysis}
(ROOT/'content/selected-r32-oneline.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
cls['problems'].update(cls_rows)
(ROOT/'content/notion-classification.json').write_text(json.dumps(cls, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(SRC/'steps_md_r32.json').write_text(json.dumps(md, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(len(problems), [(p['id'], p['difficulty'], p.get('figure') is not None) for p in problems])
