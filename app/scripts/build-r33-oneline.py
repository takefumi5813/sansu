"""R33（立体図形(2) 投影図・回転体）の代表5問を教材化する（2026-12-18）。
- 問題文・答え・細分類・難易度は Notion 問題DB の R33（代表にした5問。すべて家庭学習用H）。図は原本PDFの白紙面から切り抜いたもの（後期3 図版と同じ切り抜き）。
- H には公式解説がないので、解き筋は同じ型の N の解説（原本 p.21〜30）に合わせ、各ステップの数値を fractions で検算する。答えは公式解答（解答一覧 p.46）と一致。
- 入力：/home/claude/w/r33reps.json（Notion 登録データとページID）、/home/claude/w/figs33/*.png
- 出力：content/selected-r33-oneline.json、content/notion-classification.json（5行を追加）、dist/figs/r33/*.png
"""
import json, shutil, hashlib
from fractions import Fraction as F
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SRC = Path('/home/claude/w')
REP = json.loads((SRC/'r33reps.json').read_text())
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
    if cp: s['checkpoint'] = {'prompt': cp[0], 'answer': cp[1]}
    return s
P = {}
def add(code, uid, name, decision, ans, steps):
    P[code] = dict(u=dict(id=uid, name=name, definition=name, decision=decision), ans=ans, steps=steps)

add('R33H④-3', 'r33.rotation.frustum_trapezoid', '台形を回転→円すい台：切り取った円すいを相似で補う', '台形のななめの辺をのばして大きい円すいを作る。上底：下底が相似比。体積は大−小、側面積は大きい側面−小さい側面',
    {'parts': [vol(F(26376, 100), '体積'), area(F(2826, 10), '表面積')]},
    [st('できる立体', '台形を回転させると、円すい台（大きい円すいから小さい円すいを切り取った形）になります。上の円の半径3cm、下の円の半径6cmです。', '円すい台＝大きい円すい－小さい円すい'),
     st('切り取った円すいを補う', 'ななめの辺をのばして軸と交わる点を考えると、上の三角形と全体の三角形は相似で、相似比は 3：6＝1：2 です。台形の高さ4cm・ななめの辺5cmが、全体と小さい三角形の差1つ分にあたります。', '小さい円すい：高さ4cm・母線5cm／大きい円すい：高さ8cm・母線10cm', None, F(3, 6) == F(4, 8) == F(5, 10)),
     st('体積', '大きい円すいから小さい円すいを引きます。×3.14は最後にまとめます。', '(6×6×8－3×3×4)×1/3×3.14＝84×3.14＝263.76（cm³）', ('体積は何cm³ですか。', vol(F(26376, 100))), (F(6*6*8 - 3*3*4, 3))*PI == F(26376, 100)),
     st('表面積の分け方', '表面は「上の円」「下の円」「側面」の3つです。側面は大きい円すいの側面から小さい円すいの側面を引きます（側面積＝母線×半径×3.14）。', '上の円＋下の円＋(大きい側面－小さい側面)'),
     st('表面積', 'まとめて×3.14 します。', '(3×3＋6×6＋10×6－5×3)×3.14＝90×3.14＝282.6（cm²）', None, (9+36+60-15)*PI == F(2826, 10))])

add('R33H⑥-2', 'r33.rotation.parallelogram_across_axis', '軸をまたぐ平行四辺形を回転：折り返すと円すい台2つ', '軸の左右にまたがる図形は片側に折り返して外側の線だけを回転。交わる点の位置を相似で出す',
    {'answer': vol(F(70336, 100))},
    [st('軸をまたぐ図形は折り返す', '平行四辺形は軸の左右にまたがっています。回転させると左右は同じ円をえがくので、右側を左に折り返して重ね、外側の線だけを回転させます。', '折り返して外側の形を回転'),
     st('交わる点の位置', '折り返すと、2本のななめの線が交わります。上下の辺の長さが同じ8cmなので、交わる点は真ん中の高さ（6cmの半分の3cm）で、軸から8cmの半分の4cmの所です。', '交点：高さ3cm、軸から4cm', ('交わる点は軸から何cmの所ですか。', length(4)), F(8, 2) == 4),
     st('できる立体', '下半分は、高さ6cmの円すい（半径8cm）から、高さ3cmの円すい（半径4cm）を取った円すい台です。上半分も同じ形が逆向きについています。', '円すい台2つ'),
     st('体積', '円すい台1つ分を2倍します。', '(8×8×6×1/3－4×4×3×1/3)×2×3.14＝224×3.14＝703.36（cm³）', None, (F(8*8*6, 3) - F(4*4*3, 3))*2*PI == F(70336, 100))])

add('R33H⑥-4', 'r33.rotation.two_rectangles_height', '長方形2枚を回転→円柱2つ：体積から重なりの長さを逆算', '軸の左右で形がちがうときは折り返して外側の形を回転。×3.14の前の数で体積を比べて高さを出す',
    {'answer': length(5)},
    [st('折り返して円柱2つ', '軸の左右で形がちがうので、片側に折り返して重ねたときの外側の形を回転させます。下は横15cm・たて8cmの長方形（右の紙）、その上に左の紙（横8cm）の残りがのります。', '下：半径15cm・高さ8cmの円柱／上：半径8cmの円柱'),
     st('体積を×3.14の前の数で', '7661.6÷3.14＝2440。下の円柱は 15×15×8＝1800 です。', '2440－1800＝640', None, F(76616, 10)/PI == 2440 and 15*15*8 == 1800),
     st('上の円柱の高さ', '上の円柱の底面は 8×8＝64 なので、高さは 640÷64 です。', '640÷64＝10（cm）', ('上の円柱の高さは何cmですか。', length(10)), F(640, 64) == 10),
     st('xを求める', '左の紙のたて15cmのうち、上に出ている部分が10cmなので、残りが重なっている部分 x です。', 'x＝15－10＝5（cm）', None, 15-10 == 5)])

add('R33H⑦-3', 'r33.projection.roof_solid', '5つの面で囲まれた屋根形の立体：両端の四角すい＋まん中の三角柱', '真上・真正面から見た図で、両端を四角すい2つ、まん中を三角柱に分けて体積を足す',
    {'answer': vol(520)},
    [st('立体の形', '真上から見ると横20cm・たて10cmの長方形で、たての真ん中を稜線が通り、稜線の両はし（左右の辺から4cm内側）から四すみへ線が出ています。真正面から見ると高さ6cmの台形で、左右の4cmがななめです。屋根のような形です。', '左右の端：四角すい／まん中：三角柱'),
     st('両端の四角すい', '両端を切り取ると、底面がたて10cm・横4cmの長方形で高さ6cmの四角すいが2つできます。', '10×4×6×1/3×2＝160（cm³）', None, F(10*4*6, 3)*2 == 160),
     st('まん中の三角柱', 'まん中は、底辺10cm・高さ6cmの三角形を底面にして、長さ 20－4×2＝12cm の三角柱です。', '10×6÷2×12＝360（cm³）', ('まん中の三角柱の長さは何cmですか。', length(12)), F(10*6, 2)*(20-8) == 360),
     st('体積', '2つを合わせます。', '160＋360＝520（cm³）', None, 160+360 == 520)])

add('R33H⑦-4', 'r33.projection.cube_minus_quarter_cylinder', '立方体から四分円柱を切り取った立体：頂点・面の数と体積・表面積', '体積は立方体−四分円柱。表面積は、上の欠けた四分円と切り口の底が同じ大きさになることを使い、横の正方形2つを引いて曲面を足す',
    {'parts': [sc(12, '個', '(1)'), sc(8, '個', '(2)'), vol(F(46176, 100), '(3)'), area(F(37712, 100), '(4)')]},
    [st('立体の形', '1辺8cmの立方体の上の1つの角から、半径4cm・高さ4cmの四分円柱（円柱を4等分した1つ）を切り取った形です。', '立方体－四分円柱'),
     st('(1)(2) 頂点と面', '立方体の頂点8個のうち1個がなくなり、切り口のまわりに頂点が5個増えます。面は立方体の6面に、切り口の曲面と四分円の底の面の2つが増えます。', '頂点 8－1＋5＝12（個）、面 6＋2＝8（個）', None, 8-1+5 == 12 and 6+2 == 8),
     st('(3) 体積', '立方体から四分円柱を引きます。', '8×8×8－4×4×3.14÷4×4＝512－50.24＝461.76（cm³）', ('(3)の答えは何cm³ですか。', vol(F(46176, 100))), 512 - 4*4*PI/4*4 == F(46176, 100)),
     st('(4) 表面積の工夫', '上の面で欠けた四分円は、切り口の底（4cm下の四分円）と同じ大きさなので、上から見える面積は変わりません。欠けたのは横の2つの面の 4×4 の正方形2つ分で、そのかわりに曲面が増えます。', '立方体の表面積－4×4×2＋曲面'),
     st('(4) 表面積', '曲面は、弧の長さ（8×3.14÷4）×高さ4cm です。', '8×8×6－32＋8×3.14÷4×4＝384－32＋25.12＝377.12（cm²）', None, 384 - 32 + 8*PI/4*4 == F(37712, 100))])

REPS = ['R33H④-3', 'R33H⑥-2', 'R33H⑥-4', 'R33H⑦-3', 'R33H⑦-4']
assert list(P) == REPS
problems, units, cls_rows = [], [], {}
cls = json.loads((ROOT/'content/notion-classification.json').read_text())
for code, v in P.items():
    row = REP['rows'][code]; props = row['properties']; content = row['content']
    pid = REP['ids'][code]
    sub = props['細分類'][0].split('/')[-1]
    rel = [x.split('/')[-1] for x in props.get('関連細分類', [])]
    steps = v['steps']
    for i, s in enumerate(steps): s['id'] = f's{i+1}'
    assert 4 <= len(steps) <= 8 and any('checkpoint' in s for s in steps), code
    diff = cls['subdivisions'][sub]['base'] + props['上乗せ']
    text = content.split('## 答え')[0].replace('## 問題', '').strip()
    k = code[3:]
    fig = props.get('図', '')
    prob = {'id': code, 'unitId': v['u']['id'], 'category': 'geometry', 'domain': '立体図形', 'text': text, 'sourceText': text,
            'source': {'title': code, 'url': 'https://app.notion.com/' + pid, 'notionPageId': pid,
                       'path': 'C:/Users/tsuzu/Dropbox/算数DB/原本/5年授業/5-33 立体図形(2)-投影図・回転体-.pdf',
                       'locator': f'5年No.33 {code}（図は{fig}と同じ切り抜き）',
                       'scopeUnits': ['R33'], 'databasePath': 'C:/Users/tsuzu/Dropbox/算数DB/本文/算数DB_通常授業_後期.md',
                       'verification': '2026-12-18 Claude作成。問題文・答えは Notion 問題DB（原本から全文）と一致し、答えは公式解答（解答一覧 原本p.46）と一致。段階解説は同じ型の N の解説の解き方に合わせて作成し、各ステップの式を Python（fractions）で検算。',
                       'sourceAnswer': props['答え'], 'textOrigin': 'notion-problem-body-verbatim', 'difficultyProvenance': 'Notion細分類の基礎難度＋上乗せ。'},
            'answer': v['ans'].get('answer') or {'parts': v['ans']['parts']}, 'difficulty': diff, 'scopeUnits': ['R33'], 'homeStudy': True, 'revision': 1,
            'explanation': {'steps': steps}}
    fname = f'figs/r33/{k}.png'
    (ROOT/'dist/figs/r33').mkdir(parents=True, exist_ok=True)
    shutil.copy(SRC/'figs33'/f'{k}.png', ROOT/'dist'/fname)
    prob['figure'] = fname; prob['figureRequired'] = True
    prob['source']['figureSha256'] = hashlib.sha256((ROOT/'dist'/fname).read_bytes()).hexdigest()
    problems.append(prob)
    units.append({**v['u'], 'domain': '立体図形', 'representativeId': code, 'prerequisites': []})
    cls_rows[pid] = {'sub': sub, 'related': rel, 'difficulty': diff, 'rep': True, 'variant': False}
links = [{'from': 'r33.rotation.frustum_trapezoid', 'to': 'r33.rotation.parallelogram_across_axis', 'relation': 'extension', 'difference': '台形の円すい台から、軸をまたいで円すい台が2つできる形へ。'},
         {'from': 'r33.projection.roof_solid', 'to': 'r33.projection.cube_minus_quarter_cylinder', 'relation': 'extension', 'difference': '投影図からの体積（分けて足す）から、切り取った立体の表面積の工夫へ。'}]
analysis = [{'kind': 'selection_basis', 'detail': 'Notion問題DBのR33で「代表」にした5問。H（家庭学習用）はNの数値替えなのでHを代表にした（Nは復習プリントで使用）。回転体（P157）・投影図（P155）の、まだ代表のない上乗せ2の難易度と、問い方の角度がちがうもの（円すい台、体積から長さを逆算、屋根形の立体）を選んだ。T（R32の復習）と計算マスターは同じ細分類×難易度にすでに代表があるので代表にしない。'},
            {'kind': 'difficulty', 'detail': 'DはNotionの難易度（細分類の基礎難度＋上乗せ）。'},
            {'kind': 'scope', 'detail': 'R33は12/18に履修。直近授業をR33にする。12/11のグノレブ（No.28〜31）が終わったので、次回グノレブの範囲はR32・R33からにする（日程は未定）。'}]
out = {'problems': problems, 'units': units, 'links': links, 'analysis': analysis}
(ROOT/'content/selected-r33-oneline.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
cls['problems'].update(cls_rows)
(ROOT/'content/notion-classification.json').write_text(json.dumps(cls, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(len(problems), [(p['id'], p['difficulty']) for p in problems])
