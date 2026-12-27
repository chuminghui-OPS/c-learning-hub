# -*- coding: utf-8 -*-
"""静态站点生成器：读取 data/*.json 与同目录的 kp_*.py / meta 数据，生成整套可离线打开的题库网站。"""
import os, sys, json, re, html, shutil

SRC = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(SRC)
DATA = os.path.join(SRC, "data")
sys.path.insert(0, SRC)

import kp_basic, kp_adv
import basic_meta_1, basic_meta_2, basic_meta_3
import adv_meta_low, adv_meta_mid, adv_meta_high

# ------------------------------------------------------------------ 基础工具
def esc(s):
    return html.escape(str(s), quote=True)

def frac(num, den):
    return '<span class="frac"><span class="fn">%s</span><span class="fd">%s</span></span>' % (num, den)

def fmt_text(t):
    """普通公式文本：上下标美化（不做 HTML 转义以外的处理）"""
    t = esc(t)
    # 先保护多字符下标符号
    subs = [("ωn", "ω<sub>n</sub>"), ("ωc", "ω<sub>c</sub>"), ("ωr", "ω<sub>r</sub>"), ("ωg", "ω<sub>g</sub>"),
            ("ωb", "ω<sub>b</sub>"), ("ωm", "ω<sub>m</sub>"), ("Mr", "M<sub>r</sub>"), ("tp", "t<sub>p</sub>"),
            ("tr", "t<sub>r</sub>"), ("ts", "t<sub>s</sub>"), ("ess", "e<sub>ss</sub>"), ("Kp", "K<sub>p</sub>"),
            ("Kv", "K<sub>v</sub>"), ("Ka", "K<sub>a</sub>"), ("Gc", "G<sub>c</sub>"), ("Ti", "T<sub>i</sub>"),
            ("Td", "T<sub>d</sub>"), ("Kd", "K<sub>d</sub>"), ("ωd", "ω<sub>d</sub>"), ("ja", "j")]
    hold = []
    def put(m):
        hold.append(m); return "\x01%d\x02" % (len(hold) - 1)
    for k, v in subs:
        t = t.replace(k, put(v))
    # 上标：s2 / ζ2 / t2
    t = re.sub(r"([sζt])(\d+)", r"\1<sup>\2</sup>", t)
    t = re.sub(r"\x01(\d+)\x02", lambda m: hold[int(m.group(1))], t)
    # 常见符号
    t = t.replace("\\zeta", "ζ").replace("\\omega", "ω").replace("\\sigma", "σ").replace("\\pi", "π").replace("\\times", "×")
    return t

def _match(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == "(": d += 1
        elif s[j] == ")":
            d -= 1
            if d == 0: return j
    return -1

def plain_math(s):
    """把 (a)/(b) 形式的公式渲染成上下分式，并处理上下标。输入为原始文本。"""
    if s is None: return ""
    res, buf, i = [], [], 0
    def flush():
        if buf:
            res.append(fmt_text("".join(buf))); buf[:] = []
    while i < len(s):
        if s[i] == "(":
            j = _match(s, i)
            if j != -1 and j + 2 < len(s) + 1 and s[j + 1:j + 3] == "/(":
                k = _match(s, j + 2)
                if k != -1:
                    flush()
                    res.append('<span class="frac"><span class="fn">%s</span><span class="fd">%s</span></span>' % (
                        plain_math(s[i + 1:j]), plain_math(s[j + 3:k])))
                    i = k + 1
                    continue
        buf.append(s[i]); i += 1
    flush()
    return "".join(res)

# ------------------------------------------------------------------ 低难度 OMML 公式映射
LOW_MATH = {
    "c(t)+2c(t)+c(t)=r(t)": "c″(t)+2c′(t)+c(t)=r(t)",
    "(1)/({s}^{2}+2s+1)": frac("1", "s<sup>2</sup>+2s+1"),
    "({s}^{2}+2s+1)/(1)": frac("s<sup>2</sup>+2s+1", "1"),
    "(1)/(s+2)": frac("1", "s+2"),
    "(1)/({s}^{2})": frac("1", "s<sup>2</sup>"),
    "G_1(s)": "G<sub>1</sub>(s)",
    "G_2(s)": "G<sub>2</sub>(s)",
    "G_1(s)+G_2(s)": "G<sub>1</sub>(s)+G<sub>2</sub>(s)",
    "G_1(s)G_2(s)": "G<sub>1</sub>(s)G<sub>2</sub>(s)",
    "G_1(s)/G_2(s)": "G<sub>1</sub>(s)/G<sub>2</sub>(s)",
    "G_1(s)−G_2(s)": "G<sub>1</sub>(s)−G<sub>2</sub>(s)",
    "G(s)=(1)/(Ts+1)": "G(s)=" + frac("1", "Ts+1"),
    "G(s)=(ω_{n}^{2})/({s}^{2}+2\\zeta\\omega_ns+ω_{n}^{2})": "G(s)=" + frac("ω<sub>n</sub><sup>2</sup>", "s<sup>2</sup>+2ζω<sub>n</sub>s+ω<sub>n</sub><sup>2</sup>"),
    "ζ=1": "ζ=1", "ζ": "ζ", "\\sigma\\%": "σ%", "{K}^{∗}": "K<sup>*</sup>",
    "G(s)H(s)": "G(s)H(s)", "n>m": "n&gt;m", "n−m": "n−m", "n+m": "n+m",
    "G(jω)": "G(jω)", "A(ω)": "A(ω)", "L(ω)=20lgA(ω)": "L(ω)=20lgA(ω)",
    "\\omega\\gg1/T": "ω≫1/T", "G(s)=(1)/(s)": "G(s)=" + frac("1", "s"),
    "ω_c": "ω<sub>c</sub>", "γ": "γ", "Z=P−2N": "Z=P−2N", "Z=0": "Z=0",
    "M_r": "M<sub>r</sub>", "ω_b": "ω<sub>b</sub>", "γ={0}^{°}": "γ=0°", "ω_n": "ω<sub>n</sub>",
    "ω": "ω", "\\lg\\omega": "lgω", "ω=1/T": "ω=1/T", "t_r": "t<sub>r</sub>", "t_p": "t<sub>p</sub>",
    "t_s": "t<sub>s</sub>", "e_ss": "e<sub>ss</sub>", "\\zeta\\in(0,1)": "ζ∈(0,1)", "\\zeta\\geq1": "ζ≥1",
}
def low_math(s):
    return _low_math_raw(s) if s is not None else ""
def _low_math_raw(s):
    out, i = [], 0
    while True:
        a = s.find("⟦", i)
        if a == -1:
            out.append(esc(s[i:])); break
        out.append(esc(s[i:a]))
        b = s.find("⟧", a)
        k = s[a + 1:b]
        if k not in LOW_MATH: raise KeyError("未知低难度公式片段: " + k)
        out.append('<span class="m">' + LOW_MATH[k] + "</span>")
        i = b + 1
    return "".join(out)

# 中等 / 高难度：个别题干与选项的公式人工校正（原始 Word 为线性文本，指数/下标已失真）
STEM_FIX = {
    ("中", 6): "欠阻尼二阶系统，ζ=0.6，超调量公式 σ%=e<sup>−ζπ/√(1−ζ<sup>2</sup>)</sup>×100%，σ% 大约为（ ）",
    ("中", 19): "振荡环节 G(s)=" + frac("ω<sub>n</sub><sup>2</sup>", "s<sup>2</sup>+2ζω<sub>n</sub>s+ω<sub>n</sub><sup>2</sup>") + "，ζ=0.4，正确的（ ）",
    ("中", 24): "二阶振荡环节 ω<sub>n</sub>=5，ζ=0.4，谐振频率 ω<sub>r</sub>=ω<sub>n</sub>√(1−2ζ<sup>2</sup>)=（ ）",
    ("中", 36): "二阶系统 Φ(s)=" + frac("16", "s<sup>2</sup>+6s+16") + "，峰值时间 t<sub>p</sub>=" + frac("π", "ω<sub>n</sub>√(1−ζ<sup>2</sup>)") + "，ω<sub>n</sub>=（ ）",
    ("中", 22): "开环 G(s)=" + frac("9", "s(s+3)") + "，在截止频率 ω<sub>c</sub> 处，相角表达式 ∠G(jω<sub>c</sub>)=（ ）",
    ("中", 23): "系统在截止频率处相角 ∠G(jω<sub>c</sub>)=−140°，相角裕度 γ=（ ）",
    ("高", 34): "G(s)=" + frac("36", "s(s+12)") + " 单位负反馈，闭环的 ω<sub>n</sub> 与 ζ 为（ ）",
    ("高", 25): "振荡环节 ζ=0.3、ω<sub>n</sub>=10，谐振峰值 M<sub>r</sub>=（ ）",
    ("高", 26): "同上题，谐振频率 ω<sub>r</sub>=（ ）",
    ("高", 37): "一阶系统 G(s)=" + frac("1", "0.05s+1") + "，带宽 ω<sub>b</sub>=（ ）",
    ("高", 6): "同上题，超调量 σ%=（ ）",
}
OPT_FIX = {
    ("中", 3, "C"): "σ%=e<sup>−ζπ/√(1−ζ<sup>2</sup>)</sup>×100%",
    ("中", 8, "A"): "σ%=e<sup>−ζπ/√(1−ζ<sup>2</sup>)</sup>×100%",
    ("中", 12, "C"): "σ%=e<sup>−0.5π/√0.75</sup>×100%",
    ("中", 30, "A"): "s<sub>1</sub>=−3，s<sub>2</sub>=−4",
    ("中", 30, "B"): "s<sub>1</sub>=3，s<sub>2</sub>=4",
    ("中", 30, "C"): "s<sub>1</sub>=−2，s<sub>2</sub>=−6",
    ("中", 30, "D"): "s<sub>1</sub>=2，s<sub>2</sub>=6",
    ("中", 17, "A"): "−arctan 1",
    ("中", 17, "B"): "−arctan(1/3)",
    ("中", 17, "C"): "arctan 1",
    ("中", 17, "D"): "arctan 3",
    ("中", 7, "A"): "|G(jω<sub>c</sub>)| = " + frac("12", "ω<sub>c</sub>√(ω<sub>c</sub><sup>2</sup>+4)") + " = 1",
    ("中", 11, "A"): "劳斯阵列 s<sup>3</sup>：1，0；s<sup>2</sup>：5，K；s<sup>1</sup>：−K；s<sup>0</sup>：K",
    ("中", 15, "B"): "转折频率 ω<sub>1</sub>=" + frac("1", "βT") + "，ω<sub>2</sub>=" + frac("1", "T"),
    ("高", 15, "A"): "闭环极点为 −2±j",
    ("中", 19, "A"): "存在谐振峰值", ("中", 19, "C"): "ω<sub>r</sub>=ω<sub>n</sub>√(1−2ζ<sup>2</sup>)",
}

# ------------------------------------------------------------------ 读取题目
def load_json(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f: return json.load(f)

TYPE_NAME = {"单选": "单选题", "多选": "多选题", "判断": "判断题"}

def build_basic():
    raw = load_json("basic_raw.json")
    meta = {}
    for m in (basic_meta_1.META, basic_meta_2.META, basic_meta_3.META): meta.update(m)
    qs = []
    for r in raw:
        qid = r["id"]; m = meta[qid]
        ans = m.get("ans", r["answer"]); raw_ans = r["answer"]
        opts = [[k, plain_math(v)] for k, v in r["options"]]
        q = dict(id=qid, col="basic", set=r["set"], no=r["no"], section=r["section"], type=TYPE_NAME[r["section"]],
                 stem=plain_math(r["stem"]), opts=opts, answer=ans, raw_answer=raw_ans,
                 kp=m["kp"], exp=m["exp"], formula=m.get("formula", ""), note=m.get("note", ""))
        q["src"] = "模拟试卷（第%d套）· 第%d题" % (r["set"], r["no"])
        qs.append(q)
    return qs

def build_adv():
    qs = []
    metas = {"低": adv_meta_low.META, "中": adv_meta_mid.META, "高": adv_meta_high.META}
    lv_name = {"低": "低难度", "中": "中等难度", "高": "高难度"}
    for lv in ("低", "中", "高"):
        raw = load_json("adv_%s.json" % lv)
        meta = metas[lv]
        for r in raw:
            key = (r["section"], r["no"])
            m = meta[key]
            prefix = {"低": "L", "中": "M", "高": "H"}[lv]
            qid = "%s%s-%02d" % (prefix, "1" if r["section"] == "单选" else "2", r["no"])
            stem = STEM_FIX.get((lv, r["no"])) if r["section"] == "单选" else None
            if stem is None:
                stem = low_math(r["stem"]) if lv == "低" else plain_math(r["stem"])
            opts = []
            for k, v in r["options"]:
                if (lv, r["no"], k) in OPT_FIX and r["section"] == "多选":
                    ov = OPT_FIX[(lv, r["no"], k)]
                elif lv == "低":
                    ov = low_math(v)
                else:
                    ov = plain_math(v)
                opts.append([k, ov])
            secname = "单项选择" if r["section"] == "单选" else "多项选择"
            q = dict(id=qid, col="advanced", level=lv, no=r["no"], section=r["section"], type=TYPE_NAME[r["section"]],
                     stem=stem, opts=opts, answer=r["answer"], raw_answer=r["answer"], kp=m["kp"],
                     exp=m["exp"], formula=m.get("formula", ""), note=m.get("note", ""),
                     src="%s · %s 第%d题" % (lv_name[lv], secname, r["no"]))
            qs.append(q)
    return qs

# ------------------------------------------------------------------ 页面片段
def q_card(q, idx, col, origin_prefix=""):
    o = []
    typ = q["type"]; multi = typ == "多选题"
    tcls = "multi" if multi else ("judge" if typ == "判断题" else "")
    href = "%s/kp/%s.html#q-%s" % (col, q["kp"], q["id"])
    opts_map = {k: v for k, v in q["opts"]}
    ans = q["answer"]
    ans_txt = "；".join("%s．%s" % (c, re.sub(r"<[^>]+>", "", opts_map.get(c, ""))) for c in ans)
    o.append('<article class="q-card" id="q-%s" data-qid="%s" data-type="%s" data-answer="%s" data-col="%s" data-src="%s" data-href="%s">' % (
        q["id"], q["id"], typ, ans, col, esc(q["src"]), esc(href)))
    o.append('<div class="q-head"><span class="q-no">%02d</span><span class="q-type %s">%s</span>' % (idx, tcls, typ))
    if q.get("kp_label"): o.append('<span style="color:var(--muted)">%s</span>' % esc(q["kp_label"]))
    o.append('<span class="q-src">出处：%s</span></div>' % esc(q["src"]))
    o.append('<div class="q-stem">%s</div>' % q["stem"])
    o.append('<div class="q-opts" role="group" aria-label="选项">')
    for k, v in q["opts"]:
        o.append('<button type="button" class="q-opt" data-opt="%s"><span class="ol">%s.</span><span class="ot">%s</span></button>' % (k, k, v))
    o.append('</div>')
    o.append('<div class="q-foot"><span class="q-fb" role="status"></span>')
    if multi: o.append('<button type="button" class="q-btn q-submit" disabled>提交答案</button>')
    o.append('<button type="button" class="q-btn ok" data-mark="right" aria-pressed="false">我做对了</button>')
    o.append('<button type="button" class="q-btn no" data-mark="wrong" aria-pressed="false">我做错了</button></div>')
    o.append('<details class="q-ans"><summary>查看标准答案与解析</summary><div class="q-ans-body">')
    o.append('<div class="q-row ans"><span class="lbl">【标准答案】</span><span class="val">%s</span></div>' % esc(ans_txt))
    if q.get("note"):
        o.append('<div class="q-note">%s</div>' % q["note"])
    o.append('<div class="q-row exp"><span class="lbl">【解析】</span>%s</div>' % q["exp"])
    if q.get("formula"):
        o.append('<div class="q-formula"><div class="qf-title">公式与计算方式</div>%s</div>' % q["formula"])
    o.append('</div></details></article>')
    return "\n".join(o)

def topbar(root):
    return '''<a class="skip-link" href="#main">跳到正文</a>
  <header class="book-header">
    <button type="button" class="icon-btn" id="btn-menu" aria-label="目录" title="展开目录" aria-controls="sidebar" aria-expanded="false">☰</button>
    <a class="book-brand" href="%sindex.html"><span class="brand-mark">自控</span><span class="bt">自动控制原理题库</span></a>
    <div class="search-wrap">
      <input type="search" id="search-input" aria-label="搜索知识点、题目或解析" placeholder="搜索知识点、题目、公式…（如：劳斯 / 相角裕度 / 分离点）" autocomplete="off" aria-controls="search-results" />
      <div id="search-results" class="search-results" hidden></div>
    </div>
    <button type="button" class="icon-btn" id="btn-theme" aria-label="切换明暗主题" title="切换明暗主题">◐</button>
  </header>''' % root

CHAPTER_DESC_BASIC = {
    "第1章": "自动控制就是在没有人直接参与的情况下，使被控对象的输出按预定规律变化。本章是全书的概念地基：给定、扰动、偏差、反馈等术语，组成系统的各类元件，开环/闭环/复合等分类，以及衡量系统好坏的性能指标。",
    "第2章": "数学模型是定量分析的前提。本章从物理定律列写微分方程，经拉普拉斯变换得到传递函数，再认识典型环节、方框图与信号流图，最后落到闭环特征方程——后续稳定性、根轨迹、频域分析都建立在这一章之上。",
    "第3章": "时域分析直接研究输出随时间的变化：一阶、二阶系统的响应与性能指标；用劳斯判据判断稳定性；用终值定理与静态误差系数计算稳态误差。这是模拟卷中占比最大的部分。",
    "第4章": "根轨迹描述开环增益 K* 从 0 变到 ∞ 时闭环极点在 s 平面上的移动轨迹。掌握模值条件与相角条件、八条绘制法则（起点终点、分支数、实轴段、渐近线、分离点、虚轴交点等），就能“不解方程画出响应趋势”。",
    "第5章": "频率特性把传递函数中的 s 换成 jω，用 Nyquist 图与 Bode 图从频域看系统。重点：典型环节的幅相特性、开环对数幅频/相频曲线、截止频率与相角裕度/幅值裕度，以及 Nyquist 判据与最小相位系统。",
    "第6章": "当系统性能不满足指标时，需要引入校正装置。本章覆盖串联超前、滞后、滞后-超前校正，PID 的比例/积分/微分作用，以及反馈校正、前馈复合控制的思路与适用场合。",
    "第7章": "模拟卷还涉及离散系统、非线性系统与现代控制理论的初步概念：采样器与 Z 变换、描述函数法与相平面法、状态反馈极点配置等，以概念辨析题为主。",
}
CHAPTER_SHORT_BASIC = {
    "第1章": "自动控制的一般概念", "第2章": "控制系统的数学模型", "第3章": "线性系统的时域分析法",
    "第4章": "根轨迹法", "第5章": "线性系统的频域分析法", "第6章": "线性系统的校正方法", "第7章": "离散、非线性与现代控制初步",
}
CHAPTER_DESC_ADV = {
    "第1章": "开环与闭环的基本区别、负反馈的作用、偏差信号与典型系统示例——拔高题里也有概念送分题。",
    "第2章": "微分方程与传递函数的互化、零极点、闭环传递函数化简、典型环节与方框图规则；难度提升主要体现在带一阶微分项的微分方程与非单位反馈。",
    "第3章": "本科目计算量最大的一章：一阶/二阶系统的 ωn、ζ、σ%、tr、tp、ts，劳斯判据的完整表格与临界增益，以及静态误差系数 Kp/Kv/Ka 和 ess 的计算。",
    "第4章": "从根轨迹方程出发，计算渐近线、分离点、与虚轴交点及临界开环增益，并据此判断稳定性与参数范围。",
    "第5章": "典型环节的频率特性、开环 Bode 图的转折频率与斜率、截止频率和相角裕度、幅值裕度的计算，以及谐振峰值 M<sub>r</sub>、谐振频率 ω<sub>r</sub> 与带宽。",
    "第6章": "超前校正的最大超前角 φ<sub>m</sub>、分度系数 a 与 T 的互求；滞后校正的低频增益提升、转折频率与相角计算。",
}
CHAPTER_SHORT_ADV = {
    "第1章": "绪论与基本概念", "第2章": "数学模型", "第3章": "时域分析与稳态误差",
    "第4章": "根轨迹法", "第5章": "频域分析法", "第6章": "线性系统的校正",
}

def sidebar(col, active, mode, kps, test_counts):
    """col: basic|advanced ; mode: 'col'(专栏根目录) or 'kp'(kp 子目录) ; active: kp id / 'index' / 'test-1' / 'review' """
    pref = "" if mode == "col" else "../"
    label = "基础专栏" if col == "basic" else "拔高专栏"
    o = ['<aside class="book-sidebar" id="sidebar"><div class="side-progress" id="side-progress">0%% · 0/%d 知识点完成</div>' % len(kps)]
    o.append('<div class="side-home-links"><a href="%s../index.html">学习首页</a><a href="%s../basic/index.html">基础专栏</a><a href="%s../advanced/index.html">拔高专栏</a><a href="%sreview.html">错题复习</a></div>' % (pref, pref, pref, pref))
    o.append('<nav class="side-nav">')
    o.append('<div class="side-label">%s</div>' % label)
    o.append('<a class="side-link%s" href="%sindex.html">专栏首页与学习概览</a>' % (' active' if active == 'index' else '', pref))
    o.append('<div class="side-label">三套题目 · 单独测试</div>')
    dflt = ("模拟卷第%d套" % i for i in range(1, 4)) if col == "basic" else ("低难度 60 题", "中等难度 60 题", "高难度 60 题")
    dflt = list(dflt)
    for i in range(1, 4):
        tid = "test-%d" % i
        tc_i = test_counts[i - 1] if (test_counts and len(test_counts) >= i) else dflt[i - 1]
        o.append('<a class="side-link%s" href="%s%s.html"><span class="num">T%d</span><span class="t">%s</span></a>' % (' active' if active == tid else '', pref, tid, i, tc_i))
    last_ch = None
    for kp in kps:
        if kp["chapter"] != last_ch:
            o.append('<div class="side-label">%s · %s</div>' % (kp["chapter"], kp["chapter_title"]))
            last_ch = kp["chapter"]
        kp_href = ("kp/%s.html" % kp["id"]) if mode == "col" else ("%s.html" % kp["id"])
        o.append('<a class="side-link ch-link%s" data-lesson="%s" href="%s"><span class="dot"></span><span class="num">%02d</span><span class="t">%s %s</span></a>' % (
            ' active' if active == kp["id"] else "", kp["id"], kp_href, kp["idx"], kp["id"], esc(kp["title"])))
    o.append('<div class="side-label">学习工具</div>')
    o.append('<a class="side-link%s" href="%sreview.html">错题复习</a>' % (' active' if active == 'review' else '', pref))
    o.append('</nav></aside>')
    return "\n".join(o)

def page(title, col_class, root, body, col=None, active=None, mode="col", kps=None, test_counts=None, extra_script=""):
    if root and not root.endswith("/"):
        root = root + "/"
    if col:
        sb = sidebar(col, active, mode, kps, test_counts)
    else:
        sb = body.pop("sidebar", "")
    return '''<!DOCTYPE html>
<html lang="zh-CN" data-root="%s">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>%s</title>
  <link rel="stylesheet" href="%sassets/book.css" />
</head>
<body class="%s">
  %s
  <div class="book-shell">
    %s
    <div class="backdrop" id="backdrop" hidden></div>
    <main class="book-main" id="main" tabindex="-1">
%s
    </main>
  </div>
  <script src="%sassets/app.js"></script>%s
</body>
</html>''' % (root, esc(title), root, col_class, topbar(root), sb, body["main"], root, extra_script)

HOME_SIDEBAR_PLACEHOLDER = None

def home_sidebar(kps_b, kps_a):
    o = ['<aside class="book-sidebar" id="sidebar">']
    o.append('<div class="side-home-links"><a href="index.html">学习首页</a><a href="basic/index.html">基础专栏</a><a href="advanced/index.html">拔高专栏</a></div>')
    o.append('<nav class="side-nav"><div class="side-label">总览</div><a class="side-link active" href="index.html">学习首页</a>')
    for col, label, kps, pref in (("basic", "基础专栏 · 模拟试卷 150 题", kps_b, "basic"), ("advanced", "拔高专栏 · 三档选择题 180 题", kps_a, "advanced")):
        o.append('<div class="side-label">%s</div>' % label)
        o.append('<a class="side-link" href="%s/index.html">专栏首页</a>' % pref)
        last_ch = None
        for kp in kps:
            if kp["chapter"] != last_ch:
                o.append('<div class="side-label" style="padding-top:8px">%s · %s</div>' % (kp["chapter"], kp["chapter_title"]))
                last_ch = kp["chapter"]
            o.append('<a class="side-link%s" href="%s/kp/%s.html"><span class="num">%02d</span><span class="t">%s %s</span></a>' % (" ch-link" if col == "basic" else " ch-link", pref, kp["id"], kp["idx"], kp["id"], esc(kp["title"])))
        for i in range(1, 4):
            o.append('<a class="side-link" href="%s/test-%d.html"><span class="num">T%d</span><span class="t">%s</span></a>' % (pref, i, i, ("模拟卷第%d套" % i) if col == "basic" else ["低难度 60 题", "中等难度 60 题", "高难度 60 题"][i - 1]))
    o.append('</nav></aside>')
    return "\n".join(o)

# ------------------------------------------------------------------ 生成：知识点页
def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return re.sub(r"\s+", " ", s).strip()

def gen_kp_pages(col, kps, qs):
    by_kp = {}
    for q in qs: by_kp.setdefault(q["kp"], []).append(q)
    for i, kp in enumerate(kps):
        kp = dict(kp); kp["idx"] = i + 1
        kp["chapter_title"] = (CHAPTER_SHORT_BASIC if col == "basic" else CHAPTER_SHORT_ADV)[kp["chapter"]]
        kps[i] = kp
        list_q = by_kp.get(kp["id"], [])
        colname = "基础专栏" if col == "basic" else "拔高专栏"
        cnt = {}
        for q in list_q: cnt[q["type"]] = cnt.get(q["type"], 0) + 1
        cnt_txt = " · ".join("%s %d" % (k.replace("题", ""), v) for k, v in cnt.items())
        o = []
        o.append('<article class="chapter" data-kp-title="%s %s">' % (kp["id"], esc(kp["title"])))
        o.append('<div class="crumb"><a href="../../index.html">学习首页</a> / <a href="../index.html">%s</a> / %s · %s / 知识点 %02d</div>' % (colname, kp["chapter"], kp["chapter_title"], i + 1))
        o.append('<h1>%s · %s</h1>' % (kp["id"], esc(kp["title"])))
        o.append('<div class="meta-row"><span class="tag">%s · %s</span><span class="tag">%d 题</span><span class="tag">%s</span><a class="tag accent" href="#questions">跳到题目</a></div>' % (kp["chapter"], kp["chapter_title"], len(list_q), cnt_txt))
        o.append('<p class="lead">%s</p>' % kp["lead"])
        o.append('<section class="kp-theory" aria-label="知识点精讲">')
        o.append('<div class="kp-theory-head"><span class="kp-badge">知识点精讲</span><h2>做题前先读：本页题目用到的全部知识点</h2></div>')
        o.append(kp["theory"])
        o.append('</section>')
        o.append('<h2 id="questions">本知识点题目（%d 题）</h2>' % len(list_q))
        o.append('<div class="on-page-toc"><span>本页题目</span>%s</div>' % " ".join('<a href="#q-%s" title="%s">%02d</a>' % (q["id"], esc(strip_tags(q["stem"])[:40]), j + 1) for j, q in enumerate(list_q)))
        o.append('<div class="q-toolbar"><label class="filter-label" for="q-type-filter">题型</label><select id="q-type-filter"><option value="">全部题型（%d）</option>%s</select>' % (
            len(list_q), "".join('<option value="%s">%s（%d）</option>' % (t, t, c) for t, c in cnt.items())))
        o.append('<button type="button" class="btn" data-qaction="expand">展开全部解析</button><button type="button" class="btn" data-qaction="collapse">收起全部解析</button><span class="q-count" id="q-count">%d 题</span></div>' % len(list_q))
        for j, q in enumerate(list_q):
            o.append(q_card(q, j + 1, col))
        prev_kp = kps[i - 1] if i > 0 else None
        next_kp = kps[i + 1] if i + 1 < len(kps) else None
        o.append('<footer class="chapter-footer"><button type="button" class="mark-done" data-lesson="%s" aria-pressed="false">标记为已完成</button>' % kp["id"])
        o.append('<div class="pager">')
        if prev_kp: o.append('<a class="pager-link prev" href="%s.html"><span class="dir">← 上一个知识点</span><span class="title">%s %s</span></a>' % (prev_kp["id"], prev_kp["id"], esc(prev_kp["title"])))
        else: o.append('<span class="pager-link empty"></span>')
        if next_kp: o.append('<a class="pager-link next" href="%s.html"><span class="dir">下一个知识点 →</span><span class="title">%s %s</span></a>' % (next_kp["id"], next_kp["id"], esc(next_kp["title"])))
        else: o.append('<a class="pager-link next" href="../index.html"><span class="dir">本专栏学完了 →</span><span class="title">返回专栏首页，去做套题检验</span></a>')
        o.append('</div></footer></article>')
        html_doc = page("%s %s · %s · 自动控制原理题库" % (kp["id"], kp["title"], colname), "col-" + ("basic" if col == "basic" else "adv"), "../..", {"main": "\n".join(o)}, col=col, active=kp["id"], mode="kp", kps=kps, test_counts=[])
        with open(os.path.join(SITE, col, "kp", kp["id"] + ".html"), "w", encoding="utf-8") as f: f.write(html_doc)

# ------------------------------------------------------------------ 生成：专栏首页
def gen_col_index(col, kps, qs, tests):
    colname = "基础专栏" if col == "basic" else "拔高专栏"
    colclass = "col-basic" if col == "basic" else "col-adv"
    chapters = []
    for kp in kps:
        if not chapters or chapters[-1][0] != kp["chapter"]: chapters.append([kp["chapter"], []])
        chapters[-1][1].append(kp)
    cnt = {k["id"]: sum(1 for q in qs if q["kp"] == k["id"]) for k in kps}
    o = []
    if col == "basic":
        o.append('<article class="chapter"><p class="eyebrow">基础专栏 · 自动控制原理模拟试卷（3 套）</p>')
        o.append('<h1>基础专栏 · 三套模拟试卷</h1>')
        o.append('<p class="lead">以三套《自动控制原理模拟试卷》共 150 题打地基。学习题库把题目按 7 章 28 个知识点重新排好：每页最上方先给<b>本页题目要用到的知识点精讲</b>（概念、公式、方法、易错点），下面每道题都有<b>独立详细解析</b>；三套卷同时保留为独立的在线测试，可计时作答、自动判分。</p>')
    else:
        o.append('<article class="chapter"><p class="eyebrow">拔高专栏 · 期末选择题（低 / 中 / 高三档，共 180 题）</p>')
        o.append('<h1>拔高专栏 · 三档难度选择题</h1>')
        o.append('<p class="lead">在基础打牢之后，用低、中、高三档《自动控制原理》选择题练计算速度与综合判断：每档 60 题（单项选择 40 + 多项选择 20），合计 180 题。学习题库按 6 章 18 个知识点重排，每页先讲透本页题目要用到的公式与套路，再逐题给出可自学的详细解析；三档题目也各自保留为独立在线测试。</p>')
    o.append('<div class="study-summary">')
    o.append('<div><strong>%d</strong><span>知识点</span></div><div><strong>%d</strong><span>题卡（逐题解析）</span></div><div><strong data-stat="answered">0</strong><span>已作答题目</span></div><div><strong data-stat="accuracy">—</strong><span>做题正确率</span></div>' % (len(kps), len(qs)))
    o.append('</div>')
    o.append('<div class="title-actions"><a class="btn primary" data-resume="%s" href="kp/%s.html">开始学习 · 01</a>' % (col, kps[0]["id"]))
    for i, t in enumerate(tests, 1): o.append('<a class="btn" href="test-%d.html">%s</a>' % (i, t["short"]))
    o.append('<a class="btn" href="review.html">错题复习</a></div>')
    o.append('<div class="course-progress" data-col-progress="%s"><label for="col-progress"><span>本专栏学习题库完成度</span><span data-pct>0%%</span></label><progress id="col-progress" max="%d" value="0"></progress></div>' % (col, len(kps)))
    o.append('<h2 id="tests">三套题目 · 单独测试（在线作答 / 自动判分 / 逐题解析）</h2>')
    o.append('<p class="mod-desc">按原卷题序独立成卷，满分均为 100 分；作答过程自动保存，交卷后立即显示得分、逐题对错与解析，做错或未答的题自动进入「错题复习」。</p>')
    o.append('<div class="test-grid">')
    for i, t in enumerate(tests, 1):
        o.append('<a class="test-card" href="test-%d.html"><div class="tc-top"><span class="tc-title">%s</span><span class="tc-badge">%s</span></div><div class="tc-desc">%s</div><div class="tc-meta">%s</div><div class="tc-score" data-stat="score" data-key="%s-%d"></div></a>' % (i, t["title"], t["badge"], t["desc"], t["meta"], col, i))
    o.append('</div>')
    o.append('<div class="section-heading"><h2>学习题库 · 知识点目录</h2></div>')
    o.append('<p class="mod-desc">共 %d 章 %d 个知识点、%d 道题。点击进入知识点页：顶部是知识点精讲，下面是本知识点的全部题目与独立解析。</p>' % (len(chapters), len(kps), len(qs)))
    for ch, items in chapters:
        desc = (CHAPTER_DESC_BASIC if col == "basic" else CHAPTER_DESC_ADV)[ch]
        o.append('<h2>%s · %s</h2>' % (ch, (CHAPTER_SHORT_BASIC if col == "basic" else CHAPTER_SHORT_ADV)[ch]))
        o.append('<p class="mod-desc">%s</p>' % desc)
        o.append('<ol class="book-toc">')
        for kp in items:
            o.append('<li data-course-row="%s"><a href="kp/%s.html">%02d · %s %s</a><span class="lesson-duration">%d 题 · <span data-course-status="%s"></span></span></li>' % (kp["id"], kp["id"], kp["idx"], kp["id"], esc(kp["title"]), cnt[kp["id"]], kp["id"]))
        o.append('</ol>')
    if col == "basic":
        note = '''<div class="note-box"><div class="box-title">整理说明</div><ul>
<li><strong>题源</strong>：《自动控制原理模拟试卷》共 3 套，每套 50 题（单项选择 30 + 多项选择 10 + 判断 10），合计 150 题，全部收录。</li>
<li><strong>编排</strong>：按章节 → 知识点归入 28 个知识点页；同一道题只出现一次，保留原套次与原题号。</li>
<li><strong>答案复核</strong>：选择题答案以原卷为准并逐题验算；原卷个别多选漏选、计算笔误处已按题面订正，并在该题解析里用黄底提示「原卷答案」。</li>
<li><strong>解析</strong>：全部 150 道题的解析为重新撰写的自学版——先讲清判断依据，再说明错误选项错在哪里，最后给出可直接套用的公式。</li>
</ul></div>'''
    else:
        note = '''<div class="note-box"><div class="box-title">整理说明</div><ul>
<li><strong>题源</strong>：《自动控制原理期末选择题》三份文档：低难度 60 题、中等难度 60 题、高难度 60 题，每份均为单项选择 40 + 多项选择 20，合计 180 题，全部收录。</li>
<li><strong>编排</strong>：按章节 → 知识点归入 18 个知识点页；每题标注原难度档位与原题号。多选题「多选、少选、错选均不得分」，在线测试按 1 分/题计分，单项选择 2 分/题。</li>
<li><strong>公式排版</strong>：原 Word 中线性书写的分式、上下标已重新排版为易读的数学形式，题干与选项含义不变。</li>
<li><strong>答案复核</strong>：已逐题验算；原卷个别答案笔误（如中等难度第 6、31 题）已订正并在解析中注明。</li>
</ul></div>'''
    o.append(note)
    o.append('''<details class="learning-data" id="learning-data"><summary>学习数据 · 本地自动保存 / 导出与导入备份</summary><div class="data-body">
<p>知识点完成标记、每道题的「做对 / 做错」记录、错题本与在线测试成绩自动保存在<strong>当前浏览器本地</strong>，不上传。关闭后用同一浏览器再次打开即可继续。</p>
<p class="mod-desc">换电脑、换浏览器或清理浏览器数据前，建议先导出备份。</p>
<div class="data-actions"><button class="btn" type="button" id="export-progress">导出进度备份</button><label class="btn" for="import-progress" style="cursor:pointer">导入进度备份</label><input type="file" id="import-progress" accept=".json,application/json" hidden /></div>
<p class="data-message" id="backup-msg"></p></div></details>
</article>''')
    html_doc = page("%s首页 · 自动控制原理题库" % colname, colclass, "..", {"main": "\n".join(o)}, col=col, active="index", mode="col", kps=kps, test_counts=[t["side"] for t in tests])
    with open(os.path.join(SITE, col, "index.html"), "w", encoding="utf-8") as f: f.write(html_doc)

# ------------------------------------------------------------------ 生成：测试页
def gen_test_pages(col, qs, tests, kps):
    colname = "基础专栏" if col == "basic" else "拔高专栏"
    colclass = "col-basic" if col == "basic" else "col-adv"
    for i, t in enumerate(tests, 1):
        if col == "basic":
            list_q = [q for q in qs if q.get("set") == i]
        else:
            list_q = [q for q in qs if q.get("level") == t.get("level")]
        o = []
        o.append('<article class="chapter" id="test-root" data-col="%s" data-test="%d" data-time="%d">' % (col, i, t["time"]))
        o.append('<div class="crumb"><a href="../../index.html">学习首页</a> / <a href="../index.html">%s</a> / 在线测试</div>' % colname)
        o.append('<h1>%s</h1>' % t["full"])
        o.append('<p class="lead">%s</p>' % t["desc"])
        o.append('<div class="t-top"><span class="t-clock" id="t-clock">%02d:00</span><span class="t-stat" id="t-done">已答 <b>0</b> / %d</span><span class="spacer"></span><button type="button" class="btn small primary" id="btn-submit">交卷并查看解析</button><button type="button" class="btn small" id="btn-reset" hidden>重做本卷</button><div class="t-progress"><i id="t-bar"></i></div></div>' % (t["time"], len(list_q)))
        o.append('<div class="t-sheet" id="t-sheet" aria-label="答题卡"></div>')
        o.append('<div class="note-box"><div class="box-title">答题说明</div><ul>%s</ul></div>' % "".join('<li>%s</li>' % x for x in t["rules"]))
        o.append('<div class="result-panel" id="result-panel" hidden><h2>交卷结果</h2><div class="result-head"><div class="score-big" id="r-score">0<small>/ 100 分</small></div><div class="result-meta"><span>答对 <b id="r-right">0</b> 题</span><span>答错 <b id="r-wrong">0</b> 题</span><span>未答 <b id="r-miss">0</b> 题</span><span>用时 <b id="r-time">00:00</b></span><span>评级 <b id="r-grade">—</b></span></div></div><p class="result-tips" id="r-tip"></p></div>')
        for j, q in enumerate(list_q):
            multi = q["type"] == "多选题"
            tcls = "multi" if multi else ("judge" if q["type"] == "判断题" else "")
            if col == "basic":
                score = 2
                no_txt = "%d" % q["no"]
            else:
                score = 2 if q["section"] == "单选" else 1
                no_txt = ("单" if q["section"] == "单选" else "多") + "%d" % q["no"]
            o.append('<article class="t-q" id="tq-%d" data-qid="%s" data-type="%s" data-answer="%s" data-score="%d" data-col="%s" data-src="%s" data-kp-title="">' % (
                j + 1, q["id"], q["type"], q["answer"], score, col, esc(q["src"])))
            o.append('<div class="q-head"><span class="q-no">%d</span><span class="q-type %s">%s</span><span class="q-no">%s 分</span><span class="t-flag" hidden></span><span class="q-src">%s</span></div>' % (j + 1, tcls, q["type"], score, esc(t["origin"] + " 第%s题" % no_txt)))
            o.append('<div class="q-stem">%s</div>' % q["stem"])
            o.append('<div class="q-opts" role="group" aria-label="选项">')
            for k, v in q["opts"]:
                o.append('<button type="button" class="q-opt" data-opt="%s"><span class="ol">%s.</span><span class="ot">%s</span></button>' % (k, k, v))
            o.append('</div>')
            o.append('<div class="q-foot"><span class="q-fb" role="status"></span></div>')
            opts_map = {k: v for k, v in q["opts"]}
            ans_txt = "；".join("%s．%s" % (c, re.sub(r"<[^>]+>", "", opts_map.get(c, ""))) for c in q["answer"])
            o.append('<details class="q-ans"><summary>查看标准答案与解析</summary><div class="q-ans-body">')
            o.append('<div class="q-row ans"><span class="lbl">【标准答案】</span><span class="val">%s</span></div>' % esc(ans_txt))
            if q.get("note"): o.append('<div class="q-note">%s</div>' % q["note"])
            o.append('<div class="q-row exp"><span class="lbl">【解析】</span>%s</div>' % q["exp"])
            if q.get("formula"): o.append('<div class="q-formula"><div class="qf-title">公式与计算方式</div>%s</div>' % q["formula"])
            o.append('</div></details></article>')
        o.append('<div class="t-actions"><span class="hint">做完后点击右侧按钮交卷；未答题目按 0 分计，正确答案会一并显示。</span><button type="button" class="btn primary" id="btn-submit-bottom">交卷并查看解析</button></div>')
        o.append('</article>')
        html_doc = page("%s · %s · 自动控制原理题库" % (t["full"], colname), colclass, "..", {"main": "\n".join(o)}, col=col, active="test-%d" % i, mode="col", kps=kps, test_counts=[x["side"] for x in tests])
        # 底部交卷按钮与顶部共用逻辑
        html_doc = html_doc.replace('<script src="../assets/app.js"></script>', '<script src="../assets/app.js"></script>\n  <script>document.addEventListener("click",function(e){if(e.target&&e.target.id==="btn-submit-bottom"){var b=document.getElementById("btn-submit");if(b)b.click();}});</script>')
        with open(os.path.join(SITE, col, "test-%d.html" % i), "w", encoding="utf-8") as f: f.write(html_doc)

# ------------------------------------------------------------------ 生成：错题复习页
def gen_review(col, kps, tests):
    colname = "基础专栏" if col == "basic" else "拔高专栏"
    colclass = "col-basic" if col == "basic" else "col-adv"
    o = '''<article class="chapter"><div class="crumb"><a href="../../index.html">学习首页</a> / <a href="../index.html">%s</a> / 错题复习</div>
<h1>错题复习</h1>
<p class="lead">这里汇总你在「学习题库」里点过「我做错了」的题，以及在线测试中答错、未作答的题。错题只保存在当前浏览器本地；弄懂后点「已掌握，移出错题本」即可移除。</p>
<div id="review-root" data-col="%s">
<div class="kp-toolbar q-toolbar"><span id="review-count"></span><a class="btn" href="index.html">返回专栏首页</a><a class="btn" href="test-1.html">去做套题</a></div>
<p class="mod-desc" id="review-empty">错题本还是空的。可以先去学习题库做题，或在在线测试中交卷，做错的题会自动收集到这里。</p>
<div id="review-list"></div>
</div></article>''' % (colname, col)
    html_doc = page("错题复习 · %s · 自动控制原理题库" % colname, colclass, "..", {"main": o}, col=col, active="review", mode="col", kps=kps, test_counts=[t["side"] for t in tests])
    with open(os.path.join(SITE, col, "review.html"), "w", encoding="utf-8") as f: f.write(html_doc)

# ------------------------------------------------------------------ 生成：首页
def gen_home(kps_b, kps_a, qb, qa):
    o = []
    o.append('<article class="chapter home-hero"><p class="eyebrow">自动控制原理 · 期末复习 · 330 道题全部配逐题解析</p>')
    o.append('<h1>自动控制原理 · 分栏复习题库</h1>')
    o.append('<p class="lead">把《自动控制原理》的四份复习资料整理成两座专栏：<b>基础专栏</b>用三套模拟卷打地基，<b>拔高专栏</b>用低、中、高三档选择题练计算与综合判断。每个专栏都包含「<b>学习题库</b>」（按章节与知识点划分，每页最上方是只覆盖本页题目的知识点精讲，下面每道题都有独立详细解析）和「<b>三套题目单独做</b>」（在线作答、自动判分、错题回流）。</p>')
    o.append('<div class="study-summary"><div><strong>%d</strong><span>题卡（150 基础 + 180 拔高）</span></div><div><strong>%d</strong><span>知识点精讲页（28 + 18）</span></div><div><strong>6</strong><span>套在线测试（3 + 3）</span></div><div><strong data-stat="wrong">0</strong><span>错题本待复习</span></div></div>' % (len(qb) + len(qa), len(kps_b) + len(kps_a)))
    o.append('<h2>选择专栏</h2>')
    o.append('<div class="col-cards">')
    o.append('''<a class="col-card basic" href="basic/index.html"><div class="cc-top"><span class="cc-kicker">基础专栏 · FOUNDATION</span><span class="cc-badge">150 题 · 28 知识点</span></div>
<h3>三套模拟试卷 · 打牢地基</h3>
<p>题源《自动控制原理模拟试卷》第 1～3 套，每套 50 题（单选 30 + 多选 10 + 判断 10）。概念题与基础计算并重，覆盖第 1～7 章章章有题；适合期末第一轮系统过知识点。</p>
<div class="cc-actions"><span class="main">进入学习题库 →</span><span>模拟卷 1</span><span>模拟卷 2</span><span>模拟卷 3</span></div>
<div class="cc-meta">学习题库按 7 章 28 个知识点编排 · 每页先讲知识点再做逐题解析 · 三套卷各自可在 90 分钟内在线模考</div></a>''')
    o.append('''<a class="col-card adv" href="advanced/index.html"><div class="cc-top"><span class="cc-kicker">拔高专栏 · ADVANCED</span><span class="cc-badge">180 题 · 18 知识点</span></div>
<h3>三档难度选择题 · 强化计算</h3>
<p>题源期末选择题低 / 中 / 高三档，每档 60 题（单选 40 + 多选 20）。低难度辨析概念，中等难度练公式，高难度计算量约 80%，适合基础过关后冲刺高分。</p>
<div class="cc-actions"><span class="main">进入学习题库 →</span><span>低难度 60 题</span><span>中等难度 60 题</span><span>高难度 60 题</span></div>
<div class="cc-meta">学习题库按 6 章 18 个知识点编排 · 公式全部重排 · 每题 2 分（多选 1 分）自动判分</div></a>''')
    o.append('</div>')
    o.append('<h2>怎么用这个网站</h2>')
    o.append('<section class="kp-theory" style="margin-top:10px"><div class="kp-theory-head"><span class="kp-badge">学习路线</span><h2>建议的三步复习法</h2></div><ol class="step-list">')
    o.append('<li><b>先读知识点，再做本页题。</b>进入任一「学习题库」知识点页，先看顶部的「知识点精讲」——它只讲本页题目要用到的概念、公式和解题步骤，不堆无关内容。读完再往下做选择题；点选项立刻判对错，点「查看标准答案与解析」看逐题讲解，不会的题点「我做错了」自动收进错题本。</li>')
    o.append('<li><b>整卷模考检验。</b>每个专栏有 3 套「单独测试」，按原卷题序独立成卷、满分 100 分、自动计时与保存草稿。交卷后给出得分、逐题对错、正确答案与解析，错题自动进入该专栏的「错题复习」。</li>')
    o.append('<li><b>错题回炉。</b>用每专栏的「错题复习」集中重做标记为做错或测试答错的题；弄懂后移出错题本。学习进度、成绩与错题都只保存在本机浏览器，可在专栏首页底部导出备份。</li></ol></section>')
    o.append('<div class="note-box"><div class="box-title">覆盖范围与整理说明</div><ul>')
    o.append('<li><strong>基础专栏</strong>：《自动控制原理模拟试卷》第 1、2、3 套，每套 50 题，共 150 题；按 7 章 28 个知识点重新编排。</li>')
    o.append('<li><strong>拔高专栏</strong>：《自动控制原理期末选择题》低难度 60 题、中等难度 60 题、高难度 60 题，共 180 题；按 6 章 18 个知识点重新编排。</li>')
    o.append('<li><strong>解析与知识点</strong>：全部 330 道题均配独立解析（判断依据 + 错误选项辨析 + 可套用公式）；全部 46 个知识点页顶部的精讲为本站重新撰写。</li>')
    o.append('<li><strong>答案核对</strong>：所有选择题答案都经过逐题验算。原资料中确有笔误的少数题目已订正，并在该题解析里用黄底标注「原卷答案」与订正理由；其余与原卷保持一致。</li>')
    o.append('<li><strong>离线可用</strong>：整站为纯静态页面，无需联网、无需安装；双击 <code>index.html</code> 即可使用。搜索框支持按关键词检索全部知识点与题目。</li></ul></div>')
    o.append('</article>')
    main = "\n".join(o)
    doc = '''<!DOCTYPE html>
<html lang="zh-CN" data-root="">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>自动控制原理题库 · 基础专栏 + 拔高专栏</title>
  <meta name="description" content="自动控制原理期末复习题库：三套模拟试卷（150 题）与低中高三档选择题（180 题），按章节与知识点整理，配知识点精讲、逐题解析与 6 套在线测试。" />
  <link rel="stylesheet" href="assets/book.css" />
</head>
<body class="col-basic">
  %s
  <div class="book-shell">
    %s
    <div class="backdrop" id="backdrop" hidden></div>
    <main class="book-main" id="main" tabindex="-1">
%s
    </main>
  </div>
  <script src="assets/app.js"></script>
</body>
</html>''' % (topbar(""), home_sidebar(kps_b, kps_a), main)
    with open(os.path.join(SITE, "index.html"), "w", encoding="utf-8") as f: f.write(doc)

# ------------------------------------------------------------------ 搜索索引 + 全局数据
def gen_search_index(kps_b, kps_a, qb, qa):
    idx = []
    def add_kps(col, kps, qs):
        colname = "基础专栏" if col == "basic" else "拔高专栏"
        for kp in kps:
            n = sum(1 for q in qs if q["kp"] == kp["id"])
            text = strip_tags(kp["lead"] + " " + kp["theory"])
            idx.append({"t": "%s %s（%d 题）" % (kp["id"], kp["title"], n), "k": "%s · %s %s" % (colname, kp["chapter"], kp["chapter_title"]), "u": "%s/kp/%s.html" % (col, kp["id"]), "s": text[:900]})
            for q in qs:
                if q["kp"] != kp["id"]: continue
                blob = strip_tags(q["stem"] + " " + " ".join(v for _, v in q["opts"]) + " " + q["exp"])
                idx.append({"t": strip_tags(q["stem"])[:56] or q["src"], "k": "%s · %s %s · %s" % (colname, kp["id"], kp["title"], q["src"]), "u": "%s/kp/%s.html#q-%s" % (col, kp["id"], q["id"]), "s": blob[:400]})
    add_kps("basic", kps_b, qb)
    add_kps("advanced", kps_a, qa)
    kpmap = {}
    for kp in kps_b + kps_a:
        kpmap[kp["id"]] = {"no": "%02d" % kp["idx"], "title": kp["title"], "col": "basic" if kp["id"].startswith("b") else "advanced"}
    js = "window.SEARCH_INDEX=%s;\nwindow.ZK_KPS=%s;\nwindow.ZK_KP_POS=%s;\n" % (
        json.dumps(idx, ensure_ascii=False), json.dumps({"basic": [k["id"] for k in kps_b], "advanced": [k["id"] for k in kps_a]}), json.dumps(kpmap, ensure_ascii=False))
    with open(os.path.join(SITE, "assets", "search-index.js"), "w", encoding="utf-8") as f: f.write(js)

# ------------------------------------------------------------------ 主流程
def main():
    qb = build_basic()
    qa = build_adv()
    kps_b = [dict(k) for k in kp_basic.KPS]
    kps_a = [dict(k) for k in kp_adv.KPS]
    for i, k in enumerate(kps_b): k["idx"] = i + 1; k["chapter_title"] = CHAPTER_SHORT_BASIC[k["chapter"]]
    for i, k in enumerate(kps_a): k["idx"] = i + 1; k["chapter_title"] = CHAPTER_SHORT_ADV[k["chapter"]]
    # 给每题附上知识点标题，便于错题本显示
    kmap = {k["id"]: "%s %s" % (k["id"], k["title"]) for k in kps_b + kps_a}
    for q in qb + qa: q["kp_label"] = ""
    # 完整性校验
    ids_b = [k["id"] for k in kps_b]; ids_a = [k["id"] for k in kps_a]
    errs = []
    for q in qb + qa:
        if q["kp"] not in kmap: errs.append("未知知识点 %s in %s" % (q["kp"], q["id"]))
    for kid in ids_b + ids_a:
        if not any(q["kp"] == kid for q in qb + qa): errs.append("知识点无题目: " + kid)
    if len(set(q["id"] for q in qb + qa)) != len(qb) + len(qa): errs.append("题目 ID 重复")
    if errs:
        print("校验失败："); [print(" -", e) for e in errs]; sys.exit(1)
    # 清理旧输出
    for col in ("basic", "advanced"):
        kpdir = os.path.join(SITE, col, "kp")
        if os.path.isdir(kpdir):
            for fn in os.listdir(kpdir): os.remove(os.path.join(kpdir, fn))
    gen_home(kps_b, kps_a, qb, qa)
    gen_kp_pages("basic", kps_b, qb)
    basic_tests = []
    for sn in (1, 2, 3):
        basic_tests.append({
            "title": "模拟卷第 %d 套" % sn, "full": "模拟试卷（第 %d 套）· 在线测试" % sn, "short": "模拟卷第 %d 套" % sn,
            "badge": "50 题 / 100 分", "side": "模拟卷第%d套" % sn, "time": 90,
            "desc": "《自动控制原理模拟试卷（第%d套）》原卷 50 题，满分 100 分：单项选择 30 题×2 分，多项选择 10 题×2 分，判断 10 题×2 分。建议先完成学习题库相应知识点，再整套限时模考。" % sn,
            "meta": "建议用时 90 分钟 · 自动保存草稿", "origin": "模拟试卷（第%d套）" % sn,
            "rules": ["共 50 题，满分 100 分：单项选择 30 题、多项选择 10 题、判断 10 题，均为 2 分/题。",
                      "单选与判断只能选一项，点击选项即可改选；多项选择可勾选多项，全部选对才得分。",
                      "建议用时 90 分钟，倒计时结束会自动交卷；作答草稿自动保存在本机浏览器。",
                      "交卷后显示得分、逐题对错与完整解析，答错或未作答的题自动进入「错题复习」。"]})
    gen_col_index("basic", kps_b, qb, basic_tests)
    gen_test_pages("basic", qb, basic_tests, kps_b)
    gen_kp_pages("advanced", kps_a, qa)
    adv_tests = [
        {"level": "低", "title": "低难度 60 题", "full": "低难度选择题（60 题）· 在线测试", "short": "低难度 60 题", "badge": "60 题 / 100 分", "side": "低难度 60 题", "time": 60,
         "desc": "《自动控制原理》选择题（第1～6章）低难度 60 题：单项选择 40 题 + 多项选择 20 题。侧重基本概念与基础辨析。",
         "meta": "建议用时 60 分钟 · 单选 2 分/题，多选 1 分/题", "origin": "低难度",
         "rules": ["共 60 题，满分 100 分：单项选择 40 题，每题 2 分；多项选择 20 题，每题 1 分。", "多项选择「多选、少选、错选均不得分」，需把正确选项全部勾选后再交卷。", "建议用时 60 分钟，倒计时结束会自动交卷；作答草稿自动保存在本机浏览器。", "交卷后显示得分、逐题对错与完整解析，错题自动进入错题复习。"]},
        {"level": "中", "title": "中等难度 60 题", "full": "中等难度选择题（60 题）· 在线测试", "short": "中等难度 60 题", "badge": "60 题 / 100 分", "side": "中等难度 60 题", "time": 60,
         "desc": "《自动控制原理》选择题（中等难度）60 题：单项选择 40 题 + 多项选择 20 题。以公式套用与小计算为主。",
         "meta": "建议用时 60 分钟 · 单选 2 分/题，多选 1 分/题", "origin": "中等难度",
         "rules": ["共 60 题，满分 100 分：单项选择 40 题，每题 2 分；多项选择 20 题，每题 1 分。", "多项选择「多选、少选、错选均不得分」，需把正确选项全部勾选后再交卷。", "建议用时 60 分钟，倒计时结束会自动交卷；作答草稿自动保存在本机浏览器。", "交卷后显示得分、逐题对错与完整解析，错题自动进入错题复习。"]},
        {"level": "高", "title": "高难度 60 题", "full": "高难度选择题（60 题）· 在线测试", "short": "高难度 60 题", "badge": "60 题 / 100 分", "side": "高难度 60 题", "time": 75,
         "desc": "《自动控制原理》选择题（高难度）60 题：单项选择 40 题 + 多项选择 20 题，计算量约 80%，覆盖时域、根轨迹、频域与校正的综合计算。",
         "meta": "建议用时 75 分钟 · 单选 2 分/题，多选 1 分/题", "origin": "高难度",
         "rules": ["共 60 题，满分 100 分：单项选择 40 题，每题 2 分；多项选择 20 题，每题 1 分。", "多项选择「多选、少选、错选均不得分」，需把正确选项全部勾选后再交卷。", "建议用时 75 分钟，计算量较大，注意分配时间；倒计时结束会自动交卷。", "交卷后显示得分、逐题对错与完整解析，错题自动进入错题复习。"]},
    ]
    gen_col_index("advanced", kps_a, qa, adv_tests)
    adv_tests_full = []
    for t in adv_tests:
        tt = dict(t); tt["desc"] = tt["desc"]; tt["meta"] = ""; tt["rules"] = ["共 60 题，满分 100 分：单项选择 40 题，每题 2 分；多项选择 20 题，每题 1 分。", "多项选择「多选、少选、错选均不得分」，需把正确选项全部勾选后再交卷。", "建议用时 %d 分钟；倒计时结束会自动交卷，作答草稿自动保存在本机浏览器。" % t["time"], "交卷后显示得分、逐题对错与完整解析，错题自动进入错题复习。"]; adv_tests_full.append(tt)
    gen_test_pages("advanced", qa, adv_tests_full, kps_a)
    gen_review("basic", kps_b, basic_tests)
    gen_review("advanced", kps_a, adv_tests)
    gen_search_index(kps_b, kps_a, qb, qa)
    print("OK  基础:%d 题 / %d 知识点   拔高:%d 题 / %d 知识点" % (len(qb), len(kps_b), len(qa), len(kps_a)))
    from collections import Counter
    print("基础各知识点题数:", dict(Counter(q["kp"] for q in qb)))
    print("拔高各知识点题数:", dict(Counter(q["kp"] for q in qa)))

if __name__ == "__main__":
    main()