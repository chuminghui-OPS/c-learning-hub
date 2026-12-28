# -*- coding: utf-8 -*-
# 拔高专栏知识点精讲（第4～6章）
KPS = [
dict(id="a4-1", chapter="第4章", title="根轨迹的基本概念与根轨迹方程",
lead="根轨迹的模值条件与相角条件分别是什么？怎样判断某点是否在根轨迹上、并求出对应的根轨迹增益 K*？起点、终点、分支数有什么规律？",
theory=r'''
<p class="kp-intro">根轨迹题的第一问常常是“判断某某点是否在根轨迹上 / 求该点对应的 K* / 指出起点终点分支数”。全部由模值条件与相角条件推出。</p>
<h3>1. 定义与根轨迹方程</h3>
<ul>
<li><b>根轨迹</b>：开环系统某一参数（通常是<b>根轨迹增益 K*</b>）从 0 变到 +∞ 时，<b>闭环特征方程的根</b>在 s 平面上移动形成的轨迹。一条根轨迹上的每个点对应一个 K*。</li>
<li>根轨迹方程由闭环特征方程 <code>1+G(s)H(s)=0</code> 得到，即 <code>G(s)H(s)=−1</code>。</li>
</ul>
<div class="formula-card"><div class="fc-title">把开环传递函数写成零极点形式（首 1 形式）</div><ul>
<li><code>G(s)H(s) = K*·∏(s−z_j) / ∏(s−p_i)</code>，<code>K*</code> 为根轨迹增益（首 1 形式下的系数）。</li>
<li><b>相角条件</b>：<code>Σ∠(s−z_j) − Σ∠(s−p_i) = (2k+1)π</code>（k 为整数），即总相角为 ±180°、±540°…。</li>
<li><b>模值条件</b>：<code>|G(s)H(s)| = K*·∏|s−z_j| / ∏|s−p_i| = 1</code>，即 <code>K* = ∏|s−p_i| / ∏|s−z_j|</code>。</li>
<li><b>相角条件是充分必要条件</b>：满足相角条件的点必在根轨迹上（K* 由模值条件算出）；模值条件决定该点对应的 K*。</li>
</ul></div>
<h3>2. 根轨迹增益 K* 与开环增益 K 的换算</h3>
<ul>
<li><code>G(s)H(s)=K·∏(τ_j s+1)/［s^v∏(T_i s+1)］</code>（尾 1 形式，K 为开环增益）化成首 1 形式：每个因子 <code>τ_j s+1=τ_j(s+1/τ_j)</code>、<code>T_i s+1=T_i(s+1/T_i)</code>，所以 <code>K* = K·∏T_i / ∏τ_j</code>（分母时间常数之积除以分子时间常数之积，并把 s^v 的系数补齐）。</li>
<li>例：<code>G=10/[s(0.5s+1)]=20/[s(s+2)]</code> → <code>K*=20</code>，开环增益 <code>K=10</code>；<code>G=K/[s(s+2)(s+5)]</code> → 首 1 形式 <code>K/[s(s+2)(s+5)]</code>，本身已是首 1 形式，所以 <code>K*=K</code>；若遇到尾 1 写法（如 <code>G=K/[s(0.2s+1)(0.5s+1)]</code>），要先把各括号除成首 1 再读 <code>K*</code>。</li>
</ul>
<h3>3. 起点、终点、分支数与对称性</h3>
<div class="formula-card"><div class="fc-title">n 个开环极点 p_i，m 个开环零点 z_j（n≥m）</div><ul>
<li><b>起点（K*=0）</b>：<code>n</code> 个开环极点。理由：K*→0 时特征方程 <code>∏(s−p_i)+K*∏(s−z_j)=0</code> 的根趋于 <code>p_i</code>。</li>
<li><b>终点（K*→∞）</b>：<code>m</code> 个开环零点，以及 <code>n−m</code> 个无穷远零点（沿渐近线方向趋于无穷远）。</li>
<li><b>分支数</b>：<code>n</code>（<code>max(n,m)</code>）；根轨迹连续、关于实轴对称。</li>
<li><b>实轴上的点</b>：若某实轴点右侧开环零极点总数为奇数，则该点在根轨迹上；对应 <code>K*=∏|s−p_i|/∏|s−z_j|</code>（直接取距离乘积，注意量纲）。</li>
</ul></div>
<h3>4. 示例</h3>
<ol class="step-list">
<li><code>G(s)H(s)=K*/[s(s+2)]</code>：起点 0、−2，终点为无穷远（n−m=2），分支数 2，渐近线 ±90°，交于 −1。判断 <code>s=−1+j</code>：相角 <code>−［∠(s−0)+∠(s+2)］=−［135°+45°］=−180°</code> → 在根轨迹上；<code>K*=|s||s+2|=√2·√2=2</code>；对应开环增益 <code>K=K*/2=1</code>。</li>
<li><code>G(s)H(s)=K*(s+4)/[s(s+1)(s+2)]</code>：起点 0、−1、−2，终点 −4 及无穷远 2 个。</li>
<li><code>G(s)H(s)=K*/[s(s+1)(s+2)]</code>：实轴上根轨迹段为 [−1,0] 及 (−∞,−2]（右侧零极点数为奇数）。</li>
</ol>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>判断点在不在根轨迹上必须用<b>相角条件</b>（是否等于 (2k+1)π）；模值条件只用来算 K*。</li>
<li>相角条件中分母极点贡献为<b>负</b>，分子零点贡献为<b>正</b>。</li>
<li>起点是开环极点，终点是开环零点与无穷远。</li>
</ul></div>
'''),

dict(id="a4-2", chapter="第4章", title="根轨迹绘制法则与参数计算",
lead="渐近线、分离点、与虚轴交点、出射角怎样算？由根轨迹求临界增益、使系统稳定的 K 范围、指定 ζ 对应的 K*？增加零极点对根轨迹有何影响？",
theory=r'''
<p class="kp-intro">这是拔高计算题的主战场：给一个开环传递函数，要求画/描根轨迹，求渐近线、分离点、与虚轴交点及临界 K、稳定范围，或由根轨迹上的点反求参数。</p>
<h3>1. 八大法则（速查）</h3>
<div class="formula-card"><div class="fc-title">n 个极点 p_i，m 个零点 z_j</div><ul>
<li><b>① 起终点与分支数</b>：起于极点，终于零点（含 n−m 个无穷远零点）；分支数 n。</li>
<li><b>② 对称性、连续性</b>：关于实轴对称的连续曲线。</li>
<li><b>③ 实轴段</b>：某实轴段属于根轨迹 ⇔ 其右侧开环零极点总数（重数计）为奇数。</li>
<li><b>④ 渐近线</b>：条数 <code>n−m</code>；交点 <code>σ_a=(Σp_i−Σz_j)/(n−m)</code>；倾角 <code>φ_k=(2k+1)·180°/(n−m)</code>。n−m=1→180°；2→±90°；3→±60°、180°；4→±45°、±135°。</li>
<li><b>⑤ 分离点/会合点</b>：满足 <code>dK*/ds=0</code> 或 <code>Σ1/(d−p_i)=Σ1/(d−z_j)</code>；须检验是否位于根轨迹的实轴段上；分离点处特征方程有重根。</li>
<li><b>⑥ 与虚轴交点</b>：将 <code>s=jω</code> 代入特征方程，实部=0、虚部=0 联立求 <code>ω</code> 与临界 <code>K*</code>；或对含 K* 的劳斯表用临界条件。</li>
<li><b>⑦ 出射角/入射角</b>：<code>θ_p=180°+Σ∠(p−z_j)−Σ∠(p−p_k)</code>（k≠该极点）；<code>θ_z=180°−Σ∠(z−z_j)+Σ∠(z−p_i)</code>。</li>
<li><b>⑧ 增益计算</b>：<code>K*=|G H|分母/分子 的模值比</code>；根轨迹上任意点 <code>K*=∏|s−p_i|/∏|s−z_j|</code>。</li>
</ul></div>
<h3>2. 典型例题（按类型练）</h3>
<div class="formula-card"><div class="fc-title">渐近线</div><ul>
<li><code>G=K*/[s(s+1)(s+3)]</code>：n=3,m=0 → σ_a=−(0+1+3)/3=−4/3≈−1.33，倾角 ±60°、180°。</li>
<li><code>G=K*(s+2)/[s(s+1)(s+4)]</code>：n=3,m=1 → n−m=2；σ_a=［(0−1−4)−(−2)］/2=−1.5；倾角 ±90°。</li>
<li><code>G=K(s+1)/[s(s+2)(s+3)(s+5)]</code>：n=4,m=1 → n−m=3；σ_a=［(0−2−3−5)−(−1)］/3=−3；倾角 ±60°、180°。</li>
</ul></div>
<div class="formula-card"><div class="fc-title">分离点</div><ul>
<li><code>G=K*/[s(s+4)]</code>：<code>1/d+1/(d+4)=0 → d=−2</code>，<code>K*=|d||d+4|=4</code>。</li>
<li><code>G=K*/[s(s+2)(s+4)]</code>：<code>1/d+1/(d+2)+1/(d+4)=0 → 3d²+12d+8=0 → d=(−12±6.928)/6</code>，得 <code>d₁≈−0.845</code>（在根轨迹段 [−2,0] 上，保留）、<code>d₂≈−3.155</code>（不在根轨迹段上，舍去）。</li>
<li><code>G=K*(s+3)/[s(s+1)]</code>：<code>1/d+1/(d+1)=1/(d+3) → d²+6d+3=0 → d=−3±√6</code>，取落在根轨迹段上的解（d≈−0.55）。</li>
</ul></div>
<div class="formula-card"><div class="fc-title">与虚轴交点、临界增益、稳定范围</div><ul>
<li><code>G=K*/[s(s+1)(s+2)]</code>：特征方程 <code>s³+3s²+2s+K*=0</code>；临界 <code>K*=3×2=6</code>；辅助方程 <code>3s²+K*=0→ω=√2≈1.414</code>；稳定范围 <code>0&lt;K*&lt;6</code>。</li>
<li><code>G=K*/[s(s+2)(s+5)]</code>：<code>s³+7s²+10s+K*=0</code>；临界 <code>K*=70</code>；<code>ω=√10≈3.16</code>；稳定 <code>0&lt;K*&lt;70</code>。</li>
<li><code>G=K*/[s(s+1)(s+2)(s+3)]</code>：特征方程 <code>s⁴+6s³+11s²+6s+K*=0</code>；劳斯表 <code>s⁴</code> 行 <code>1, 11, K*</code>，<code>s³</code> 行 <code>6, 6</code>，<code>s²</code> 行 <code>(6×11−6)/6=10</code> 与 <code>K*</code>，<code>s¹</code> 行 <code>(10×6−6K*)/10=6−0.6K*</code>，<code>s⁰</code> 行 <code>K*</code>。全正要求 <code>0&lt;K*&lt;10</code>；临界 <code>K*=10</code>，由 <code>s²</code> 行写辅助方程 <code>10s²+10=0</code>，得振荡频率 <code>ω=1 rad/s</code>。</li>
</ul></div>
<h3>3. 由根轨迹确定性能参数</h3>
<ul>
<li><b>使系统稳定的 K 范围</b>：根轨迹全部进入左半平面之后对应的 K* 区间（结合虚轴交点与起点）。</li>
<li><b>指定阻尼比 ζ 的 K*</b>：在 s 平面上作与负实轴夹角 <code>β=arccosζ</code> 的射线，与根轨迹交于 s₀，再用模值条件求 <code>K*</code>。例 <code>G=K*/[s(s+2)]</code>，<code>ζ=0.707</code>：射线方向 −135°，轨迹为圆/直线段交点 <code>s=−1+j</code>，<code>K*=2</code>。</li>
<li><b>临界等幅振荡</b>：虚轴交点对应的 ω 即等幅振荡频率，对应 K* 为临界增益。</li>
</ul>
<h3>4. 增加开环零极点的影响</h3>
<ul>
<li><b>增加开环零点</b>：根轨迹向左半平面弯曲（被零点吸引），渐近线条数 n−m 减少，稳定范围扩大，动态性能改善（如超前校正即引入零点）。</li>
<li><b>增加开环极点</b>：根轨迹向右弯曲，渐近线条数增加、更靠右，稳定范围缩小，甚至使系统对任何 K 都不稳定（如增加积分环节）。</li>
<li>零点越靠近虚轴或越靠近原极点，影响越显著；成对出现的偶极子（零极点相距很近）对根轨迹外形影响可忽略。</li>
<li><b>参数根轨迹</b>：若变化参数不是 K*（如某时间常数 T），把特征方程整理成 <code>1+T·G′(s)=0</code> 的形式，再按常规根轨迹法则画。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>渐近线交点公式是 <code>(Σp−Σz)/(n−m)</code>，分子是“极点和减零点和”。</li>
<li>分离点方程有多个根时必须检验是否在根轨迹实轴段上，且对应的 K* 必须为正值。</li>
<li>临界增益用劳斯表求时别忘了辅助方程是用来求 ω 的。</li>
</ul></div>
'''),

dict(id="a5-1", chapter="第5章", title="频率特性与 Nyquist 图（拔高）",
lead="怎样由传递函数写 G(jω) 并求幅频、相频、实频、虚频？Nyquist 曲线的起点、终点、与实轴交点的规律是什么？如何快速画出典型系统的 Nyquist 草图？",
theory=r'''
<p class="kp-intro">拔高题会直接给 G(s) 让你写 G(jω) 或求 A(ω)、φ(ω)、U(ω)、V(ω)，也会考 Nyquist 图起点、终点以及与负实轴交点的判断。</p>
<h3>1. 由 G(s) 到 G(jω)：三条路</h3>
<div class="formula-card"><div class="fc-title">G(jω)=G(s)|_(s=jω)</div><ul>
<li><b>幅相形式</b>：<code>A(ω)=|G(jω)|</code>，<code>φ(ω)=∠G(jω)</code>，<code>G(jω)=A(ω)e^(jφ(ω))</code>。</li>
<li><b>实虚形式</b>：把分母实数化，<code>G(jω)=U(ω)+jV(ω)</code>；<code>A=√(U²+V²)</code>，<code>φ=atan2(V,U)</code>。</li>
<li><b>典型例</b>：<code>G(s)=1/(Ts+1)</code> → <code>G(jω)=1/(1+jωT)=(1−jωT)/(1+ω²T²)</code>，<code>U=1/(1+ω²T²)</code>，<code>V=−ωT/(1+ω²T²)</code>；<code>A=1/√(1+ω²T²)</code>，<code>φ=−arctan(ωT)</code>。Nyquist 曲线是<b>下半平面</b>的一个半圆（圆心 (1/2,0)，半径 1/2）。</li>
<li><b>例</b>：<code>G(s)=10/[(s+1)(s+2)]</code> → <code>G(jω)=10/[(2−ω²)+j3ω]</code>；<code>ω=0</code>：U=5，V=0，A=5，φ=0°；<code>ω→∞</code>：A→0，φ→−180°。</li>
</ul></div>
<h3>2. Nyquist 图的起点与终点（开环 G(jω)H(jω)）</h3>
<div class="formula-card"><div class="fc-title">看型别 v 与阶数差 n−m</div><ul>
<li><b>起点 ω→0⁺</b>：<code>A(0)=K/（分母各因子在 ω=0 的值）</code>（0 型）；相角 = 0°（0 型）、−90°（I 型）、−180°（II 型）、−270°（III 型）。0 型起点在实轴上 <code>(K, j0)</code>；含积分环节的起点在无穷远。</li>
<li><b>终点 ω→∞</b>：一般 <code>A→0</code>，相角趋于 <code>−(n−m)×90°</code>；若 n=m，终点在实轴上有限值；若 G 含纯延迟，幅值仍趋于 0 但相角趋于 −∞。</li>
<li><b>与负实轴交点</b>：令 <code>φ(ω)=−180°</code>（或 V=0 且 U&lt;0）解出 <code>ω_g</code>，交点坐标为 <code>(−|G(jω_g)|, j0)</code>。</li>
<li><b>例</b>：<code>G=K/[s(s+1)(s+2)]</code>：起点 ω→0，A→∞，φ→−90°（沿虚轴负半轴下来）；终点 A→0，φ→−270°（沿正虚轴方向趋近原点）。与负实轴交点满足 <code>atanω+atan(ω/2)=90° → ω=√2</code>，<code>|G(j√2)|=K/(√2·√3·√6)=K/6</code>，交点 <code>(−K/6, j0)</code>；临界 <code>K=6</code> 时曲线过 (−1,j0)。</li>
<li><b>例</b>：<code>G=K/[s(Ts+1)]</code>（I 型）：<code>φ=−90°−atan(ωT)</code> 从 −90° 到 −180°，曲线位于第三象限，不与负实轴相交（只无限趋近原点）；<code>A=K/(ω√(1+ω²T²))</code> 单调减小。</li>
</ul></div>
<h3>3. 频率特性的几个概念辨析</h3>
<ul>
<li>频率特性是系统对<b>正弦输入</b>的<b>稳态</b>响应特性，输出与输入同频；只由系统结构和参数决定，与输入幅值无关（线性系统）。</li>
<li>频率特性是传递函数令 <code>s=jω</code> 的结果，两者一一对应（对线性定常系统）；但频率特性只描述正弦稳态，不直接给出时域瞬态响应。</li>
<li>Nyquist 图的横、纵坐标是 <code>U(ω)</code>、<code>V(ω)</code>，不是 ω 与 A(ω)；Bode 图横坐标才是对数频率 <code>lgω</code>。</li>
<li>由 Nyquist 曲线<u>不能</u>直接读出时域超调量、调节时间；但可由曲线与 (−1,j0) 的位置关系判断闭环稳定性与稳定裕度。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>惯性环节 <code>1/(1+jωT)</code> 的 Nyquist 图在下半平面（相角为负，滞后），不是上半平面。</li>
<li>起点相角由积分环节个数决定：v=1 → −90°，v=2 → −180°；终点相角按 <code>−(n−m)×90°</code> 算。</li>
<li>求与负实轴交点时要确认交点在 (−∞, 0) 段上，交点幅值是以 (−1,j0) 为稳定边界的临界增益的倒数关系。</li>
</ul></div>
'''),

dict(id="a5-2", chapter="第5章", title="典型环节的频率特性与计算",
lead="比例、积分、惯性、振荡、微分、延迟各环节的 A(ω)、φ(ω)、L(ω)、斜率、转折频率？由对数幅频图的折线怎样反推传递函数？",
theory=r'''
<p class="kp-intro">这一节是频域题的计算零件库：给出传递函数求某频率下的幅值/分贝/相角，或给 Bode 图反求环节与参数。</p>
<h3>1. 典型环节频域特性表（必背）</h3>
<div class="formula-card"><div class="fc-title">A(ω)、φ(ω)、对数幅频 L(ω)</div><ul>
<li><b>比例 K</b>：<code>A=K</code>，<code>φ=0°</code>，<code>L=20lgK</code>（水平线）。</li>
<li><b>积分 1/s（或 K/s）</b>：<code>A=1/ω</code>（<code>K/ω</code>），<code>φ=−90°</code>，<code>L=−20lgω</code>（<code>20lgK−20lgω</code>），过 ω=1（或 ω=K）0 dB，<b>−20 dB/dec</b>。</li>
<li><b>惯性 1/(Ts+1)</b>：<code>A=1/√(1+ω²T²)</code>，<code>φ=−arctan(ωT)</code>；转折频率 <code>ω=1/T</code>；低频 0 dB，高频 <b>−20 dB/dec</b>；转折处 −3 dB、−45°；实际曲线在转折处比渐近线低 3 dB。</li>
<li><b>振荡 ωn²/(s²+2ζωn s+ωn²)</b>：<code>A=1/√［(1−ω²/ωn²)²+(2ζω/ωn)²］</code>，<code>φ=−arctan［(2ζω/ωn)/(1−ω²/ωn²)］</code>（ω&gt;ωn 时在 −90°~−180°）；转折频率 <code>ωn</code>；高频 <b>−40 dB/dec</b>；<code>A(ωn)=1/(2ζ)</code>，<code>φ(ωn)=−90°</code>；<code>ζ&lt;0.707</code> 有谐振峰。</li>
<li><b>理想微分 s</b>：<code>A=ω</code>，<code>φ=+90°</code>，<b>+20 dB/dec</b>；<b>一阶微分 Ts+1</b>：<code>A=√(1+ω²T²)</code>，<code>φ=+arctan(ωT)</code>，转折 1/T，高频 +20 dB/dec。</li>
<li><b>纯延迟 e^(−τs)</b>：<code>A=1</code>，<code>L=0 dB</code>，<code>φ=−ωτ</code>（rad）=−57.3ωτ（度），随 ω 线性下降；不影响幅频只影响相频。</li>
</ul></div>
<h3>2. 由 Bode 图（渐近线）反求传递函数</h3>
<ol class="step-list">
<li>看低频段斜率：<code>0 dB/dec → v=0</code>；−20 → v=1；−40 → v=2；−60 → v=3。</li>
<li>求 K：把低频段直线延长至 <code>ω=1</code>，读高度 <code>L₁=20lgK</code>，<code>K=10^(L₁/20)</code>；或利用直线过某点 <code>(ω₀, L₀)</code>：<code>20lgK=L₀+20v·lgω₀</code>。</li>
<li>从低频向高频找每个转折频率，看斜率“变化量”：变 −20 说明有一个惯性环节 <code>1/(T s+1)</code>（<code>T=1/ω_c</code>）；变 −40 说明振荡环节或两个同频惯性；变 +20 说明一阶微分 <code>Ts+1</code>；变 +40 说明二阶微分。</li>
<li>若某转折处斜率变化 −40 且附近有尖峰（ζ&lt;0.5 时），则是振荡环节，再按峰高求 ζ。</li>
<li>检验：把各环节相乘得到 <code>G(s)</code>，核对高频段总斜率 = <code>−20(n−m) dB/dec</code>。</li>
</ol>
<div class="formula-card"><div class="fc-title">反求示例</div><ul>
<li>低频段水平，高度 <code>20lgK=20 dB</code> → K=10；第一个转折 <code>ω=2</code> 后斜率 −20 → 惯性 <code>T=0.5</code>；第二个转折 <code>ω=10</code> 后斜率 −40 → 再一个惯性 <code>T=0.1</code>。→ <code>G(s)=10/［(0.5s+1)(0.1s+1)］</code>。</li>
<li>低频段斜率 −20 dB/dec，延长线过 <code>ω=1</code> 时 20 dB → K=10，v=1；转折 <code>ω=4</code> 后斜率 −40 → <code>G(s)=10/［s(0.25s+1)］</code>。</li>
<li>惯性环节转折频率：<code>1/(4s+1)</code> → 0.25 rad/s；<code>1/(0.25s+1)</code> → 4 rad/s。</li>
<li>转折处 <code>G=16/［s(0.5s+1)］</code>，<code>ω=2</code>：<code>|G|=16/(2×√2)=5.66</code>，<code>L=15 dB</code>；<code>ω→</code> 高频斜率 −40 dB/dec。</li>
</ul></div>
<h3>3. 某频率下的幅值与相角计算</h3>
<div class="formula-card"><div class="fc-title">逐因式取模相乘、取角相加</div><ul>
<li><code>G=6/［s(s+1)(0.5s+1)］</code>，求 ω=2：<code>|G|=6/［2×√5×√2］=6/6.32=0.949</code>，<code>L≈−0.46 dB</code>；<code>φ=−90°−atan2−atan1=−90°−63.4°−45°=−198.4°</code>。</li>
<li><code>G=10/［s(s+1)(s+5)］</code>，求 ω=1：<code>|G|=10/(1×√2×√26)=10/7.21=1.387</code>，<code>L≈2.84 dB</code>。</li>
<li><code>G=K/［s(s+1)(s+5)］</code>，求 <code>ω=√5</code> 时相角：<code>−90°−atan√5−atan(√5/5)=−90°−65.9°−24.1°=−180°</code>。</li>
</ul></div>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li><code>L=20lgA</code>：A=0.707 对应 −3 dB；A=2 对应 +6 dB；A=10 对应 20 dB；不要写成 10lg。</li>
<li>振荡环节高频斜率是 −40 dB/dec（二阶），惯性是 −20（一阶）。</li>
<li>反求转折频率时 <code>T=1/ω</code>，不是 <code>T=ω</code>。</li>
</ul></div>
'''),

dict(id="a5-3", chapter="第5章", title="Bode 图与开环频率特性计算（拔高）",
lead="开环对数幅频曲线的低频段、中频段、高频段各说明什么？怎样画折线？怎样按折线写出传递函数并求截止频率处的频率特性？",
theory=r'''
<p class="kp-intro">把典型环节的折线叠加成开环 Bode 图，并反过来从图中读出型别、增益、转折频率与环节；再结合稳态误差、相角裕度考查。</p>
<h3>1. 低频段、中频段与高频段各管什么</h3>
<div class="formula-card"><div class="fc-title">最小相位系统的三段论</div><ul>
<li><b>低频段</b>（ω→0）：斜率 <code>−20v dB/dec</code> 由积分环节个数（型别）决定；高度（延长到 ω=1 处的分贝值 <code>20lgK</code>）决定开环增益 K；两者共同决定<b>静态误差系数与稳态误差</b>。</li>
<li><b>中频段</b>（0 dB 附近）：决定<b>动态性能与稳定裕度</b>。截止频率 ω_c 处 <code>L=0 dB</code>，中频段斜率越陡（如 −40 dB/dec）相角裕度越小；通常希望 ω_c 附近斜率为 −20 dB/dec。</li>
<li><b>高频段</b>（ω→∞）：斜率由阶数差 <code>−(n−m)×20 dB/dec</code> 决定，反映对高频噪声的抑制能力；高频幅值越小抗噪声越好。</li>
<li>低频段的<b>斜率</b>由积分环节个数决定，与谐振峰值无关；低频段的<b>高度</b>决定静态误差系数。</li>
</ul></div>
<h3>2. 画开环 Bode 图的步骤</h3>
<ol class="step-list">
<li>写成尾 1 标准形：<code>G(s)H(s)=K·∏(τs+1)/［s^v·∏(Ts+1)·∏(s²/ωn²+2ζs/ωn+1)］</code>。</li>
<li>标出起点：<code>ω=1</code>，<code>L=20lgK</code>；低频段斜率 <code>−20v dB/dec</code> 画到第一个转折频率。</li>
<li>列出所有转折频率从小到大；每过一个转折频率，按对应环节改变斜率（惯性 −20、振荡 −40、一阶微分 +20、二阶微分 +40）。</li>
<li>若两个转折频率重合，斜率变化相加（如两个惯性同频 → −40）。</li>
<li>相频曲线按各环节相角相加；渐近线在转折处有误差（惯性处 −3 dB，振荡处按 ζ 修正）。</li>
</ol>
<div class="formula-card"><div class="fc-title">画图示例：G(s)=100/[s(0.1s+1)(0.01s+1)]</div><ul>
<li>K=100 → <code>20lg100=40 dB</code>；v=1 → 起始斜率 −20 dB/dec。</li>
<li>转折 <code>ω₁=10</code>（T=0.1），斜率 −20→−40；转折 <code>ω₂=100</code>（T=0.01），斜率 −40→−60。</li>
<li>求 ω_c：在 10~100 段，直线过 (10, 20 dB) 斜率 −40：<code>L=20−40(lgω−1)=0 → lgω=1.5 → ω_c≈31.6 rad/s</code>（这是渐近线估算）。精确解 <code>100/[ω√(1+0.01ω²)√(1+0.0001ω²)]=1</code>：试 <code>ω=30.2</code>，分母 <code>=30.2×√10.12×√1.091=30.2×3.181×1.045≈100.4</code>，故真实 <code>ω_c≈30.2 rad/s</code>；此时 <code>φ(30.2)=−90°−atan3.02−atan0.302≈−90°−71.7°−16.8°=−178.5°</code>，<code>γ≈1.5°</code>，已非常接近临界稳定（该开环系统相位穿越频率 <code>ω_g=√1000≈31.6</code>，<code>|G(jω_g)|≈0.91</code>，<code>h≈1.1</code>）。</li>
<li>例：<code>G=10/[s(0.1s+1)(0.01s+1)]</code>：精确求 <code>ω_c</code> 须解 <code>10/[ω√(1+0.01ω²)√(1+0.0001ω²)]=1</code>。试算 <code>ω=7.85</code>：分母 <code>=7.85×√1.616×√1.006=7.85×1.271×1.003≈10.0</code>，故 <code>ω_c≈7.85 rad/s</code>（注意：渐近线在 ω=10 处才穿过 0 dB，但转折频率附近实际曲线比渐近线低约 3 dB，所以真实 ωc 略小于 10）。<code>φ(ω_c)=−90°−arctan(0.785)−arctan(0.0785)=−90°−38.1°−4.5°=−132.6°</code> → <code>γ≈47.4°</code>。</li>
</ul></div>
<h3>3. 低频段与稳态误差、高频段与噪声</h3>
<ul>
<li>低频段斜率 −20 dB/dec（I 型）→ 对阶跃稳态误差为 0，对斜坡误差 1/K_v；低频段延长线在 ω=1 处 40 dB → K=100。</li>
<li>低频段水平（0 型）→ 对阶跃有差；水平线高度 <code>20lgK</code>。</li>
<li>高频段斜率越负、幅值越低 → 高频衰减越大 → 抗高频干扰越好（带宽窄）；带宽大则高频通过多。</li>
<li>由 Bode 图求 <code>ω_c</code>、<code>ω_g</code>、<code>γ</code>、<code>h</code>：<code>ω_c</code> 是 L 曲线与 0 dB 线交点；<code>φ(ω_g)=−180°</code> 求 ω_g，再用 L(ω_g) 读（或算）<code>h=−L(ω_g) dB</code>。</li>
</ul>
<h3>4. 由 Bode 图反求传递函数（综合示例）</h3>
<div class="formula-card"><div class="fc-title">折线特征 → 环节</div><ul>
<li>低频段 −20 dB/dec，过 <code>ω=1</code> 时 26 dB（<code>K≈20</code>）；在 <code>ω=2</code> 处折为 −40 dB/dec（惯性，T=0.5）；在 <code>ω=20</code> 处折为 −60（惯性，T=0.05）。→ <code>G(s)=20/［s(0.5s+1)(0.05s+1)］</code>。</li>
<li>低频水平 0 dB 段到 <code>ω=0.5</code>，高度 12 dB（K≈4）；之后 −20 dB/dec 到 <code>ω=4</code>，斜率再减 20（T=0.25）；<code>ω=4</code> 处 <code>L=12−20lg(4/0.5)=12−18.06≈−6.1 dB</code>。G(s)=4/［(2s+1)(0.25s+1)］。</li>
</ul></div>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>低频段斜率看的是<b>渐近线/对数幅频曲线</b>的低频部分，不是相频；斜率由积分环节（型别）决定，不由阻尼比决定。</li>
<li>求 ω_c 时注意所在斜率段，分几段列直线方程别算错。</li>
<li>“各转折频率处渐近线与实际曲线重合”错误：惯性转折处实际低 3 dB，振荡处更低。</li>
</ul></div>
'''),

dict(id="a5-4", chapter="第5章", title="截止频率、稳定裕度与参数计算",
lead="ωc、ωg、γ、h 的定义与计算方法？由 γ>0、h>1 判断稳定性时适用条件是什么？改变开环增益 K 对 γ、h 与快速性有何影响？",
theory=r'''
<p class="kp-intro">稳定裕度既是概念题也是计算题：给 G(s) 求 ω_c、γ、ω_g、h；或者反过来，给指标求 K 的范围、判断系统稳定性。设 G(s)H(s) 为开环传递函数。</p>
<h3>1. 四个量的定义与算法</h3>
<div class="formula-card"><div class="fc-title">先求 ωc 再求 γ；先求 ωg 再求 h</div><ul>
<li><b>截止频率 ω_c</b>：<code>|G(jω_c)|=1</code>，即 <code>L(ω_c)=0 dB</code>。求法：把 <code>|G(jω)|</code> 的模表达式列成方程，解出 ω。</li>
<li><b>相角裕度 γ</b>：<code>γ=180°+φ(ω_c)</code>。</li>
<li><b>相位穿越频率 ω_g</b>：<code>φ(ω_g)=−180°</code>。求法：把 φ(ω) 表达式令等于 −180°，解出 ω。</li>
<li><b>幅值裕度 h</b>：<code>h=1/|G(jω_g)|</code>；分贝 <code>20lg h=−20lg|G(jω_g)|</code>。</li>
<li><b>稳定判据</b>（开环稳定/最小相位系统）：<code>γ&gt;0°</code> 且 <code>h&gt;1</code>（0 dB）⇔ 闭环稳定；<code>γ=0</code> 或 <code>h=1</code> ⇔ 临界；<code>γ&lt;0</code> 或 <code>h&lt;1</code> ⇔ 不稳定。</li>
<li>工程常取 <code>γ=30°～60°</code>，<code>h≥6 dB</code>（h≥2）。</li>
</ul></div>
<h3>2. 典型计算</h3>
<div class="formula-card"><div class="fc-title">标准题型</div><ul>
<li><code>G=10/［s(s+1)(0.1s+1)］</code>：先求 ω_c：<code>10/(ω√(ω²+1)√(0.01ω²+1))=1</code>。试 ω=2.5：分母=2.5×2.69×1.03=6.93 → 1.44；ω=3：3×3.162×1.044=9.90 → ≈1 → <code>ω_c≈3</code>；<code>γ=180°−90°−atan3−atan0.3=90°−71.6°−16.7°=1.7°</code>（裕度很小，接近临界）。<code>ω_g</code>：<code>atanω+atan0.1ω=90° → ω_g=√10≈3.16</code>；<code>|G(jω_g)|=10/(3.16×3.317×1.048)=0.911</code>→<code>h=1.10</code>（≈0.8 dB）。</li>
<li><code>G=4/［s(s+1)］</code>：<code>ω_c</code>：<code>ω⁴+ω²−16=0 → ω²=(−1+√65)/2=3.531 → ω_c=1.879</code>；<code>γ=90°−atan1.879=90°−62.0°=28.0°</code>；<code>φ=−180°</code> 只在 ω→∞ 才趋近，故 <code>h=∞</code>（h(dB)=∞，系统对 K 变化条件稳定）。</li>
<li><code>G=20/［s(0.5s+1)(0.1s+1)］</code>：由 <code>atan(0.5ω)+atan(0.1ω)=90° → 0.5ω×0.1ω=1 → ω_g=√20≈4.47</code>；<code>|G(jω_g)|=20/(4.47×√6×√1.2)=20/(4.47×2.449×1.095)=20/12.0=1.667</code>，<code>h=1/1.667=0.6</code>（<code>Kg=20lg0.6=−4.4 dB&lt;0</code>，闭环不稳定）；<code>ω_c</code>：解 <code>20/[ω√(1+0.25ω²)√(1+0.01ω²)]=1</code>，试 ω=5.72：分母 <code>5.72×√9.18×√1.327=5.72×3.030×1.152=19.97</code> → <code>ω_c≈5.72</code>；<code>φ(ω_c)=−90°−atan(2.86)−atan(0.572)=−90°−70.7°−29.8°=−190.5°</code>，<code>γ≈−10.5°</code>，同样说明闭环不稳定。</li>
</ul></div>
<h3>3. 稳定裕度的物理意义与变化规律</h3>
<ul>
<li><b>γ、h 越大</b>：相对稳定性越好，闭环超调越小、振荡越弱、对参数变化越不敏感；但响应会变慢、带宽变窄。不是越大越好。</li>
<li><b>增大开环增益 K</b>：幅频整体上移 → ω_c 右移；相频右移后相角更滞后 → γ 减小、h 减小 → 稳定性变差；若原来不稳定，增大 K 只会更不稳定。</li>
<li><b>减小 K</b>：ω_c 左移 → γ 增大（利用低频较大相角）、h 增大 → 稳定性变好但响应变慢、稳态误差增大。</li>
<li><b>γ 与 ζ 的关系</b>（二阶典型系统）：<code>ζ≈γ/100</code>（度）；如 γ=60° 对应 ζ≈0.6，γ=30° 对应 ζ≈0.3，σ% 相应增大。</li>
<li><b>h 与稳定性</b>：开环稳定系统 h&gt;1 是闭环稳定的必要条件之一，同时还需要 γ&gt;0；两者缺一不可（对条件稳定系统，ω_g 可能不存在或 h→∞）。</li>
<li><b>幅值裕度与相角裕度关系</b>：<code>h</code> 在 <code>ω_g</code> 处定义，<code>γ</code> 在 <code>ω_c</code> 处定义；<code>20lg h</code> 的分贝值等于 <code>−L(ω_g)</code>。</li>
</ul>
<h3>4. 给定裕度求参数的题型</h3>
<ol class="step-list">
<li>如要求 <code>γ≥45°</code>：写出 <code>γ=180°+φ(ω_c)=45°</code> 得 <code>φ(ω_c)=−135°</code>，由此求 ω_c（与 K 无关的频率），再由 <code>K=|G₀(jω_c)|⁻¹</code> 求 K 的最大值。</li>
<li>如要求 <code>h≥6 dB</code>：解 <code>φ(ω_g)=−180°</code> 求 ω_g，令 <code>20lg|K G₀(jω_g)|≤−6 dB</code> 解 K 范围。</li>
<li>综合取两个条件的交集，同时注意 K&gt;0 且系统稳定。</li>
</ol>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>定义别混：<code>γ</code> 用 <b>ω_c</b> 处的相角；<code>h</code> 用 <b>ω_g</b> 处的幅值（倒数）。</li>
<li><code>20lg h=−L(ω_g)</code>：若 <code>L(ω_g)=−10 dB</code>，则 <code>20lg h=10 dB</code>，h=3.16，不是 −10 dB。</li>
<li>“增大开环增益一定能提高相角裕度”错误，通常降低；相角裕度定义本身与 K 无直接关系，但 ω_c 随 K 移动。</li>
</ul></div>
'''),

dict(id="a5-5", chapter="第5章", title="Nyquist 稳定判据与最小相位系统（拔高）",
lead="Z=P−2N 中 Z、P、N 各代表什么？开环不稳定系统怎样用 Nyquist 判据判断闭环稳定性？最小相位系统与非最小相位系统的根本区别是什么？",
theory=r'''
<p class="kp-intro">Nyquist 判据的拔高考查点：含开环右极点（P&gt;0）时不能用“包围即不稳定”的简化结论；要会用 Z=P−2N 计算；还要能区分最小相位与非最小相位系统。</p>
<h3>1. Nyquist 稳定判据（穿越计数形式）</h3>
<div class="formula-card"><div class="fc-title">Z = P − 2N</div><ul>
<li><b>Z</b>：闭环系统在 s 右半平面的极点数；<b>Z=0 表示闭环稳定</b>，Z&gt;0 表示不稳定且有 Z 个右半平面闭环极点。</li>
<li><b>P</b>：<b>开环</b>传递函数 <code>G(s)H(s)</code> 在 s 右半平面的极点数（开环不稳定极点个数）。</li>
<li><b>N</b>：ω 从 0 到 +∞ 时，开环 Nyquist 曲线在实轴 <code>(−∞, −1)</code> 段上的<b>正穿越次数减负穿越次数</b>。<br>正穿越：曲线<b>由上向下</b>穿过该段（相角增加方向）；负穿越：由下向上穿过。曲线从该段上出发（起于 (−∞,−1)）或终止于该段算半个穿越。</li>
<li>判据的另一表述：令 ω 从 −∞ 到 +∞ 的完整 Nyquist 曲线（含镜像）包围 (−1,j0) 点的圈数为 <code>N_enc</code>（逆时针为正），则 <code>Z=P−2N_enc</code>；两种表述等价，做题按题目采用的约定。</li>
</ul></div>
<h3>2. 各种情形的结论</h3>
<ul>
<li><b>开环稳定 P=0</b>：<code>Z=−2N</code> → 曲线不穿越（不包围）(−1,j0) → Z=0 → 闭环稳定；有穿越（包围）→ N≠0 → Z&gt;0 → 不稳定。</li>
<li><b>开环不稳定 P&gt;0</b>：此时允许曲线包围 (−1,j0)，只要包围方向与次数满足 <code>N=P/2</code>，仍可得 Z=0 → 闭环稳定（“用反馈镇定不稳定对象”）。所以“Nyquist 曲线包围 (−1,j0) 就一定不稳定”是错的，必须看 P。</li>
<li><b>临界情况</b>：曲线穿过 (−1,j0) 点，或 N 取半整数边界 → 闭环有纯虚根 → 临界稳定。</li>
<li><b>γ、h 判据的适用范围</b>：<code>γ&gt;0 且 h&gt;1 ⇔ 稳定</code>只对开环稳定的最小相位系统成立；对 P&gt;0 的系统不能用这个简化结论。</li>
</ul>
<h3>3. 最小相位系统与非最小相位系统</h3>
<div class="formula-card"><div class="fc-title">定义与判别</div><ul>
<li><b>最小相位系统</b>：传递函数在 s 右半平面<b>既无极点也无零点</b>，且不含纯延迟环节 <code>e^(−τs)</code>（全部零、极点位于左半平面或原点）。</li>
<li><b>非最小相位系统</b>：在右半 s 平面有零点（或极点），或者含纯延迟环节。例如 <code>G(s)=(1−s)/(1+s)</code>、<code>G(s)=1/(s−1)</code>、<code>G=e^(−τs)/(s+1)</code> 都是非最小相位系统。</li>
<li><b>最小相位系统的性质</b>：① 相同幅频特性下，其相频滞后最小（相角变化范围最小）；② 幅频特性与相频特性<b>唯一对应</b>，知道幅频即可求出相频，可由 Bode 幅频图唯一确定传递函数；③ 低频段斜率直接反映型别；④ Nyquist 判据可简化。</li>
<li><b>非最小相位系统的特点</b>：幅频相同而相频不同（相频滞后更大），不能仅由幅频确定传递函数；右半平面零点使阶跃响应出现反向起始（下冲）或超调增大，控制更难；纯延迟环节幅值为 1、相角 <code>−ωτ</code> 随频率无限滞后，严重消耗相角裕度。</li>
<li>右半平面零点对根轨迹的“吸引”是反向的（把根轨迹往右拉），不利于稳定性。</li>
</ul></div>
<h3>4. 典型判断示例</h3>
<ol class="step-list">
<li><code>G(s)=10/［s(s+1)(s+2)］</code>（P=0）：前面求得与负实轴交点 <code>(−K/6, j0)</code>，K=10 时交点实部 −10/6≈−1.67&lt;−1，Nyquist 曲线包围 (−1,j0)（有两次穿越？在 (−∞,−1) 段上由下向上穿过一次），N=−1 → Z=0−2(−1)=2 → 有 2 个右半平面闭环极点 → 不稳定，与劳斯表（K&lt;6 稳定）一致。</li>
<li><code>G(s)=(s+3)/［s(s−1)］</code> 类（P=1）：按 Z=P−2N 计算，若 N=0.5 → Z=0 → 闭环稳定，说明开环不稳定≠闭环不稳定。</li>
<li>判断最小相位：<code>G₁=(s+2)/(s+1)</code> 是；<code>G₂=(2−s)/(s+1)</code> 不是（右零点）；<code>G₃=e^(−0.5s)/(s+1)</code> 不是（右半平面无零极点，但含有纯延迟 <code>e^(−0.5s)</code>，属于非最小相位环节）。</li>
</ol>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>P 是<b>开环</b>右半平面极点数，不是闭环；Z 才是闭环右半平面极点数。</li>
<li>半穿越要按题目约定计 0.5；曲线过 (−1,j0) 是临界，不能算稳定。</li>
<li>“传递函数在右半平面有零点”属于非最小相位系统，相位滞后比同幅频的最小相位系统大。</li>
</ul></div>
'''),

dict(id="a5-6", chapter="第5章", title="谐振峰值、带宽与频域性能指标（拔高）",
lead="谐振频率 ωr、谐振峰值 Mr 的公式与存在条件？闭环带宽 ωb 怎样计算？Mr、ωr、ωb 与 ζ、ωn、超调量、调节时间之间怎样换算？",
theory=r'''
<p class="kp-intro">拨高题在频域指标上要求会算：给 ω_n、ζ 求 M_r、ω_r、ω_b，或由 M_r 反求 ζ 再由 ζ 求 σ%、t_s。</p>
<h3>1. 二阶系统（振荡环节/典型二阶闭环）的谐振参数</h3>
<div class="formula-card"><div class="fc-title">Φ(s)=ωn²/(s²+2ζωn s+ωn²)，0&lt;ζ&lt;1</div><ul>
<li><b>存在条件</b>：<code>0&lt;ζ&lt;√2/2≈0.707</code> 时幅频特性有谐振峰；<code>ζ≥0.707</code> 无谐振峰，<code>M_r=1</code>（低频值），<code>ω_r=0</code>（习惯说“不存在”）。</li>
<li><b>谐振频率</b>：<code>ω_r=ω_n√(1−2ζ²)</code>（<code>ω_r&lt;ω_n</code>；ζ 越小越接近 ω_n）。</li>
<li><b>谐振峰值</b>：<code>M_r=1/(2ζ√(1−ζ²))=(1/2ζ)/√(1−ζ²)</code>。ζ 越小 <code>M_r</code> 越大。</li>
<li>数值：ζ=0.707 → Mr=1；ζ=0.6 → <code>Mr=1/(1.2×0.8)=1.042</code>，<code>ω_r=0.529ω_n</code>；ζ=0.5 → <code>Mr=1.155</code>，<code>ω_r=0.707ω_n</code>；ζ=0.4 → <code>Mr=1.364</code>，<code>ω_r=0.825ω_n</code>；ζ=0.3 → <code>Mr=1.747</code>，<code>ω_r=0.906ω_n</code>；ζ=0.2 → <code>Mr=2.55</code>，<code>ω_r=0.959ω_n</code>。</li>
<li>由 <code>M_r</code> 反求 ζ：<code>M_r²(4ζ⁴−4ζ²+1)=1</code> 解出 <code>ζ</code>（取 0&lt;ζ&lt;0.707 的解）。常用值：Mr=1.155→ζ=0.5；Mr=1.364→ζ=0.4；Mr=2.55→ζ≈0.2。</li>
</ul></div>
<h3>2. 闭环带宽 ω_b</h3>
<div class="formula-card"><div class="fc-title">带宽定义与公式</div><ul>
<li><b>定义</b>：闭环幅频 <code>|Φ(jω)|</code> 下降到低频值（通常为 1，即 0 dB）的 <code>1/√2≈0.707</code>（−3 dB）时所对应的频率 <code>ω_b</code>；<code>(0, ω_b)</code> 为带宽。</li>
<li><b>一阶系统</b> <code>Φ=1/(Ts+1)</code>：<code>ω_b=1/T</code>；<code>Φ=K/(Ts+1)</code> 的 <code>ω_b</code> 仍为 <code>1/T</code>。</li>
<li><b>二阶系统</b>（单位低频增益）：<code>ω_b=ω_n√［(1−2ζ²)+√(4ζ⁴−4ζ²+2)］</code>。</li>
<li>典型值：ζ=0.707：<code>ω_b=ω_n</code>（因为 <code>1−2ζ²=0</code>，<code>√(4ζ⁴−4ζ²+2)=√1=1</code>）；ζ=0.5：<code>ω_b=ω_n√(0.5+√1.25)=ω_n√1.618=1.272ω_n</code>；ζ=0.4：<code>ω_b=ω_n√(0.68+√1.4624)=ω_n√(0.68+1.209)=ω_n√1.889=1.374ω_n</code>；ζ=0.2：<code>ω_b=ω_n√(0.92+√1.8464)=ω_n√(0.92+1.359)=ω_n√2.279=1.510ω_n</code>；ζ→0：<code>ω_b→√(1+√2)·ω_n≈1.554ω_n</code>。</li>
</ul></div>
<h3>3. 频域指标与时域指标的换算关系</h3>
<ul>
<li><b>Mr 与 σ%</b>：<code>M_r</code> 增大 ⇔ ζ 减小 ⇔ <code>σ%</code> 增大（相对稳定性变差）；一般用 <code>σ%≈16%＋…</code> 或查 ζ 换算：ζ=0.5 → Mr=1.155、σ%=16.3%；ζ=0.4 → Mr=1.364、σ%=25.4%；ζ=0.3 → Mr=1.747、σ%=37.2%；ζ=0.2 → Mr=2.55、σ%=52.7%。</li>
<li><b>ω_b 与 t_s</b>：带宽越大响应越快，<code>t_s≈4/(ζω_n)</code> 随 ω_n 增大而减小，而 <code>ω_b</code> 随 ω_n 增大而增大，两者近似反比：<code>ω_b·t_s ≈ 常数</code>（约 6～8，随 ζ 变）。</li>
<li><b>ω_c 与 ω_b</b>：开环截止频率 ω_c 与闭环带宽 ω_b 同量级（二阶典型系统 <code>ω_b≈(1.3~1.6)ω_c</code> 的说法随教材而异），ω_c 大则响应快。</li>
<li><b>γ 与 ζ、Mr、σ%</b>：<code>γ</code> 越大 → <code>ζ</code> 越大 → <code>Mr</code> 越小 → <code>σ%</code> 越小 → 平稳性越好。</li>
<li><b>带宽的工程意义</b>：带宽大 → 响应快、复现快速信号能力强、能通过高频信号，但也<b>易引入高频噪声</b>、抗干扰能力差；带宽小 → 响应慢、抗高频噪声好。</li>
</ul>
<h3>4. 计算示例</h3>
<div class="formula-card"><div class="fc-title">正反算各一</div><ul>
<li><code>Φ=100/(s²+10s+100)</code>：<code>ω_n=10</code>，<code>ζ=10/20=0.5</code>；<code>ω_r=7.07 rad/s</code>，<code>M_r=1.155</code>；<code>ω_b=12.72 rad/s</code>；<code>σ%=16.3%</code>；<code>t_s(2%)=4/(0.5×10)=0.8 s</code>；<code>t_p=π/(10×0.866)=0.363 s</code>。</li>
<li>测得二阶系统 <code>M_r=1.364</code>：得 ζ≈0.4；若 <code>ω_r=8.25 rad/s</code> → <code>ω_n=ω_r/0.825=10 rad/s</code>；<code>σ%≈25.4%</code>；<code>t_s(2%)=4/(0.4×10)=1 s</code>；<code>t_p=π/(10×0.9165)=0.343 s</code>。</li>
<li>一阶系统 <code>Φ=1/(0.1s+1)</code>：<code>ω_b=10 rad/s</code>；<code>t_s(2%)=4T=0.4 s</code>；带宽增大到 20 rad/s（T=0.05）则 <code>t_s=0.2 s</code>。</li>
</ul></div>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li><code>ζ≥0.707</code> 时无谐振峰，不要代公式算 Mr（会得到 ≤1 的不存在值）。</li>
<li><code>ω_r</code> 的根号内是 <code>1−2ζ²</code>，不是 <code>1−ζ²</code>（后者是 ω_d）；又因为 <code>1−2ζ²&lt;1−ζ²&lt;1</code>，所以 <code>ω_r&lt;ω_d&lt;ω_n</code>（ζ 越接近 0.707，ωr 越接近 0；ζ≥0.707 后不再有谐振峰）。</li>
<li>带宽变大响应快，但抗高频噪声能力<b>变差</b>；“带宽越窄越容易振荡”错误（振荡看 ζ）。</li>
</ul></div>
'''),

dict(id="a6-1", chapter="第6章", title="校正的基本概念与相位超前校正",
lead="串联校正、反馈校正、前馈校正分别怎样连接？超前网络的传递函数、最大超前角、最大超前频率和参数 a、T 怎样计算？超前校正的设计步骤与优缺点是什么？",
theory=r'''
<p class="kp-intro">拔高题在这里要求会算超前网络的 <code>φ_m、a、ω_m、T</code>，以及给定要求（相角裕度、稳态误差、ω_c）时能说出或算出一个超前校正装置。</p>
<h3>1. 校正方式与分类（速记）</h3>
<div class="formula-card"><div class="fc-title">位置决定名称</div><ul>
<li><b>串联校正</b>：校正装置串联在前向通道（比较点之后）——最常用；分<b>超前、滞后、滞后-超前</b>三种网络；PID 的 PI/PD 也分别相当于滞后/超前校正。</li>
<li><b>反馈校正（并联校正）</b>：校正装置与部分前向环节构成局部反馈；可抑制被包围环节的参数波动和非线性，改善性能。</li>
<li><b>前馈校正（复合校正）</b>：给定或扰动经前馈通道引入；按扰动前馈不改变闭环特征方程，不影响稳定性。</li>
<li>校正目的：改变系统结构与参数（加入校正装置），使系统的稳、准、快指标满足要求。</li>
</ul></div>
<h3>2. 相位超前网络</h3>
<div class="formula-card"><div class="fc-title">Gc(s) = (1+aTs)/(1+Ts)，a&gt;1；或带增益形式 aGc(s)</div><ul>
<li>零点 <code>−1/(aT)</code>、极点 <code>−1/T</code>，因 a&gt;1 有 <code>−1/T &lt; −1/(aT)</code>，<b>极点 −1/T 在零点 −1/(aT) 的左侧</b>（零点更靠近原点）。低频增益 1（0 dB），高频增益 a（<code>20lg a</code> dB）→ 高频噪声被放大 a 倍。</li>
<li>两个转折频率：<code>ω₁=1/(aT)</code>、<code>ω₂=1/T</code>；中心频率 <code>ω_m=1/(T√a)</code>；在 <code>ω_m</code> 处提供<b>最大超前角</b> <code>φ_m</code>，同时提供 <code>10lg a</code> dB 的幅值提升。</li>
<li><b>最大超前角</b> <code>sinφ_m=(a−1)/(a+1)</code>，<code>φ_m=arcsin［(a−1)/(a+1)］</code>；反解 <code>a=(1+sinφ_m)/(1−sinφ_m)</code>。</li>
<li><b>参数互求</b>：<code>ω_m=1/(T√a)</code> ⇔ <code>T=1/(ω_m√a)</code>；由转折频率：<code>T=1/ω₂</code>，<code>a=ω₂/ω₁</code>。</li>
<li>数值：a=2→φm=19.5°；a=3→30°；a=4→36.9°；a=5→41.8°；a=6→46.0°；a=9→53.1°；a=10→54.9°；a=16→61.9°。φm=40°→a=4.60；φm=45°→a=5.83；φm=50°→a=7.55；φm=30°→a=3。</li>
</ul></div>
<h3>3. 超前校正的设计步骤（频域法）</h3>
<ol class="step-list">
<li>由稳态误差要求确定开环增益 K（满足稳态精度）。</li>
<li>按 K 画原系统 Bode 图，求原截止频率 <code>ω_c0</code> 与相角裕度 <code>γ₀</code>（若不稳定则 γ₀&lt;0）。</li>
<li>确定需要补充的最大超前角：<code>φ_m = γ_req − γ₀ + Δ</code>，其中 <code>Δ=(5°～12°)</code> 为补偿校正后截止频率右移引起的相角下降（经验取 5°～10°）。</li>
<li>由 <code>φ_m</code> 算 <code>a=(1+sinφ_m)/(1−sinφ_m)</code>；求 <code>10lg a</code>。</li>
<li>在新的截止频率 <code>ω_m</code> 处应满足 <code>L₀(ω_m)=−10lg a</code>（原系统幅值在该点恰被超前网络的 +10lg a 抬到 0 dB），由此从原 L₀ 曲线上解出 <code>ω_m</code>。</li>
<li><code>T=1/(ω_m√a)</code>，写出 <code>G_c(s)=(1+aTs)/(1+Ts)</code>；必要时把 <code>a</code> 倍增益的调整一并纳入 K。</li>
<li>校验：新 <code>ω_c≈ω_m</code>，<code>γ=180°+φ₀(ω_m)+φ_m</code> 是否满足要求，否则重选 Δ 迭代。</li>
</ol>
<div class="formula-card"><div class="fc-title">设计小例</div><ul>
<li>原系统 <code>G₀=K/［s(s+1)］</code>，要求 K_v=... 设 K=...，若原 <code>ω_c0=2 rad/s</code>，<code>γ₀=180°−90°−atan2=90°−63.4°=26.6°</code>；要求 γ≥45°，取 Δ=8.4°，则 <code>φ_m=45°−26.6°+8.4°=26.8°</code> → <code>a=(1+0.451)/(1−0.451)=2.64</code> → <code>10lg a≈4.2 dB</code>；在 L₀ 上找 L₀(ω_m)=−4.2 dB 的频率得 ω_m，再由 <code>T=1/(ω_m√a)</code> 定 T。</li>
<li>若已知 <code>a=4，ω_m=5</code>：<code>T=1/(5×2)=0.1</code>，<code>G_c=(1+0.4s)/(1+0.1s)</code>，<code>φ_m=36.9°</code>，提供 +6 dB。</li>
<li>若 <code>G_c=(1+0.4s)/(1+0.1s)</code>：a=4，转折 2.5 rad/s 与 10 rad/s，<code>ω_m=√(2.5×10)=5 rad/s</code>。</li>
</ul></div>
<h3>4. 超前校正的优缺点与适用性</h3>
<ul>
<li><b>优点</b>：提供正相移，提高相角裕度；提高截止频率和带宽，加快响应；可改善动态性能、使不稳定系统稳定。</li>
<li><b>缺点</b>：高频增益放大 a 倍，抗高频噪声能力下降；最大超前角有限（一般 <code>φ_m≤60°～65°</code>，对应 a≤15～20），若原系统相角滞后过大（如含大时间常数或多个惯性）需多级串联；对稳态精度无直接改善（不改变低频增益与型别）。</li>
<li><b>不适用</b>：原系统在 ω_c 处相角已接近 −180° 且需补的角度超过 60°；要求大幅减小稳态误差；要求抑制高频噪声。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>a 的公式：<code>a=(1+sinφm)/(1−sinφm)</code>，不是 <code>(1−sin)/(1+sin)</code>。</li>
<li>超前网络是<b>极点在零点左侧</b>，高频增益大（a 倍）；转折频率小的是零点 1/(aT)。</li>
<li>设计时 <code>φ_m</code> 要在所需相角基础上<b>加</b> 5°～12° 的补偿量，不是减。</li>
</ul></div>
'''),

dict(id="a6-2", chapter="第6章", title="相位滞后校正与校正装置参数",
lead="滞后网络的传递函数、转折频率、高频衰减与最大滞后角怎样计算？为什么它能提高稳态精度又不明显损失相角裕度？滞后校正的设计步骤与适用场合是什么？",
theory=r'''
<p class="kp-intro">拔高题对滞后校正的要求：会认参数、会求转折频率与相角、能说清“为什么能提高稳态精度/为什么截止频率减小”，并了解与超前校正的选用区别。</p>
<h3>1. 相位滞后网络</h3>
<div class="formula-card"><div class="fc-title">Gc(s) = (1+Ts)/(1+βTs)，β&gt;1（常采用带增益形式 βGc(s)）</div><ul>
<li><b>零点</b> <code>−1/T</code>，<b>极点</b> <code>−1/(βT)</code>；<code>β&gt;1</code> ⇒ <code>−1/T &lt; −1/(βT)</code>，零点在极点<b>左侧</b>，极点转折频率更低。</li>
<li><b>转折频率</b>：<code>ω₁=1/(βT)</code>（极点，第一个转折），<code>ω₂=1/T</code>（零点，第二个转折）；<code>ω₂/ω₁=β</code>。</li>
<li><b>增益</b>：低频增益 1；高频增益 <code>1/β</code>（高频被衰减 β 倍，<code>−20lgβ</code> dB）；若取 <code>βGc(s)=β(1+Ts)/(1+βTs)</code>：低频增益 β（<code>20lgβ</code> dB），高频增益 1。</li>
<li><b>相角</b>：<code>φ(ω)=arctan(ωT)−arctan(ωβT)&lt;0</code>（滞后）；<b>最大滞后角</b> <code>φ_m=arcsin［(β−1)/(β+1)］</code>，出现在 <code>ω_m=1/(T√β)</code>。</li>
<li>数值：β=10→φm=54.9°，ωm 处衰减 10 dB；β=5→φm=41.8°；β=4→36.9°；β=2→19.5°。</li>
</ul></div>
<h3>2. 滞后校正的作用机理</h3>
<ul>
<li><b>提高稳态精度</b>：采用带增益 β 的滞后网络时，低频段增益提高 β 倍，静态误差系数（Kp、Kv、Ka）扩大 <b>β 倍</b>，稳态误差变为原来的 1/β（或减小到 1/β）。</li>
<li><b>提高/保持相角裕度</b>：网络对中高频的衰减使开环幅频曲线下移，新截止频率 <code>ω_c</code> 降低；原系统在较低频率处相角滞后较小（离 −180° 更远），因此相角裕度得以保持或增大。<b>注意它是靠降低 ω_c 间接获得相角裕度，而不是像超前网络那样“直接提供”正相移。</b></li>
<li><b>代价</b>：截止频率降低 → <b>带宽变窄、响应变慢、调节时间变长</b>。</li>
<li><b>设计原则</b>：把零点转折频率 <code>ω₂=1/T</code> 放在新截止频率 <code>ω_c</code> 的左边足够远处（常取 <code>ω₂=(0.1～0.25)ω_c</code>），使 <code>ω_c</code> 处的滞后相角尽量小（如 <code>ω_c=10ω₂</code> 时滞后约 −5.7°）；若把转折频率放在 ω_c 附近会产生很大滞后，反而降低相角裕度。</li>
</ul>
<h3>3. 滞后校正的频域设计步骤</h3>
<ol class="step-list">
<li>由稳态误差要求定 K（或由 K 与 β 共同满足）。</li>
<li>作原系统 Bode 图，求原 <code>ω_c0</code>、<code>γ₀</code>。</li>
<li>按要求的 <code>γ_req</code> 选定新的截止频率 <code>ω_c</code>：在原相频曲线上找满足 <code>φ₀(ω_c)=−180°+γ_req+(5°～12°)</code> 的频率作为 <code>ω_c</code>（新 ω_c&lt;原 ω_c0）。</li>
<li>求衰减量：<code>20lgβ = −20lg|G₀(jω_c)|</code>（即 <code>β=1/|G₀(jω_c)|</code> 用未加滞后网络的 K 系统在 ω_c 处的幅值倒数），把曲线在该处压低到 0 dB。</li>
<li>取 <code>ω₂=1/T=(0.1～0.25)ω_c</code>，则 <code>T=(4～10)/ω_c</code>；<code>ω₁=ω₂/β</code>，<code>βT=1/ω₁</code>。</li>
<li>写出 <code>G_c(s)=(1+Ts)/(1+βTs)</code>（并按需决定是否把 β 归入开环增益），校验 γ、h 与稳态误差。</li>
</ol>
<div class="formula-card"><div class="fc-title">计算小例</div><ul>
<li><code>G_c=(1+10s)/(1+100s)</code>：T=10，βT=100 → β=10；ω₂=1/T=0.1 rad/s，ω₁=1/(βT)=0.01 rad/s；高频衰减 20dB；<code>ω_m=1/(10√10)=0.0316 rad/s</code>，最大滞后 54.9°；<code>ω=0.1</code> 处：<code>φ=atan1−atan10=45°−84.3°=−39.3°</code>，<code>|Gc|=√2/√101=0.141</code>（−17 dB）。</li>
<li>设计例：要求新 <code>ω_c=2 rad/s</code>，原系统在 2 rad/s 的幅值为 20 dB，则 <code>20lgβ=20 dB→β=10</code>；取 <code>ω₂=0.1ω_c=0.2→T=5 s</code>，<code>βT=50 s</code>；<code>G_c=(1+5s)/(1+50s)</code>，<code>ω₁=0.02 rad/s</code>、<code>ω₂=0.2 rad/s</code>。</li>
<li>若取带增益形式：<code>βG_c=10(1+5s)/(1+50s)</code>，低频增益 20 dB，K_v 扩大 10 倍。</li>
</ul></div>
<h3>4. 滞后校正的适用与不足</h3>
<ul>
<li><b>适用</b>：① 动态性能（稳定裕度、超调）已可，稳态精度不足；② 要求高频抗噪声（希望带宽窄）；③ 原系统在 ω_c 附近相角已经滞后很大、超前校正补不过来，但低频段相角储备较好。</li>
<li><b>不足</b>：降低带宽和响应速度；时间常数大，物理实现需较大电容/电阻；在截止频率附近产生附加滞后；不能“显著提高带宽”，也不能“直接增大相位裕量”。</li>
<li><b>与超前对比</b>：超前——提 γ、提 ω_c、提带宽、高频噪声大、不改善稳态；滞后——提稳态精度、降 ω_c、降带宽、响应慢、利用低频相角储备；滞后-超前——两者兼得，适用于同时要求稳态精度与动态性能的场合。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>滞后网络：<b>极点</b>对应频率 <code>ω₁=1/(βT)</code>（更低），<b>零点</b>对应 <code>ω₂=1/T</code>；转折频率之比 <code>ω₂/ω₁=β</code>。</li>
<li>“滞后校正直接增大相位裕量”错误；“滞后校正能提高系统带宽/加快响应”错误。</li>
<li>设计时零点转折频率应<b>远离</b>（小于）截止频率（如 0.1ω_c），不是放在 ω_c 处。</li>
</ul></div>
'''),
]