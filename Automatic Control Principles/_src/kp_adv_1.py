# -*- coding: utf-8 -*-
# 拔高专栏知识点精讲（第1～3章）
KPS = [
dict(id="a1-1", chapter="第1章", title="开环控制系统与闭环控制系统",
lead="开环、闭环、复合控制的结构本质区别是什么？负反馈为什么能减小稳态误差？闭环控制又有哪些代价？生活中的例子怎样归类？",
theory=r'''
<p class="kp-intro">拔高题库的第 1 题组围绕“开环 vs 闭环”展开，常考生活实例归类、结构判断、闭环优缺点，以及按扰动/给定补偿的概念。把结构和结论对齐即可。</p>
<h3>1. 三种控制方式的结构</h3>
<div class="formula-card"><div class="fc-title">看“输出有没有反馈回来参与控制”</div><ul>
<li><b>开环控制</b>：控制器—执行机构—被控对象—输出，<b>没有反馈通道</b>，输出量不影响控制作用。控制作用是单向的。结构简单、成本低、调试方便；但抗干扰能力差、精度取决于元件精度。</li>
<li><b>闭环控制（反馈控制）</b>：输出量经测量元件反馈到输入端，在比较点与给定值求差得到偏差 <code>e=r−b</code>，<b>按偏差控制</b>。负反馈下偏差逐渐被消除，输出跟随给定。</li>
<li><b>复合控制</b>：前馈（开环）通道 + 反馈（闭环）回路组合。</li>
</ul></div>
<h3>2. 常见实例归类（选择题高频）</h3>
<ul>
<li><b>开环</b>：普通洗衣机（按设定程序定时运转，不检测衣物洁净度）、定时交通信号灯、按固定时间加热的电饭锅（无温度反馈的简易型）、开环电压放大电路。</li>
<li><b>闭环</b>：恒温箱/空调控温、恒压供水、稳压电源、雷达天线跟踪、导弹制导、人体体温调节、带速度反馈的电机调速、自动门（检测到人或门位后动作）。判断标准：是否对<b>被控量进行检测并反馈回来比较</b>。</li>
</ul>
<h3>3. 闭环控制的优点、代价与局限</h3>
<ul>
<li><b>优点</b>：① 能抑制<b>反馈回路内部</b>的扰动（如负载变化、电源波动）；② 能减小系统元器件参数变化、非线性等对输出的影响（灵敏度降低）；③ 稳态精度高、跟踪性能好；④ 可通过校正灵活改善性能。</li>
<li><b>代价与局限</b>：① 结构复杂、元件多、成本高；② 存在<b>稳定性问题</b>，设计不当会振荡甚至不稳定；③ 可能引入噪声；④ 闭环不一定比开环快。</li>
<li><b>负反馈与正反馈</b>：负反馈使偏差减小（比较点“−”），是控制的基石；正反馈使偏差发散，一般只用于振荡器。闭环稳定工作依靠负反馈。</li>
<li><b>灵敏度</b>：单位负反馈闭环传递函数对前向通道增益的灵敏度 <code>S=1/(1+G)</code>，开环增益 G 越大，参数波动的影响越小。</li>
</ul>
<h3>4. 扰动与补偿</h3>
<ul>
<li><b>扰动信号</b>：使被控量偏离给定值的外部作用；扰动越靠近输出端、越在反馈回路外，闭环抑制能力越弱；反馈回路内部的扰动可被抑制。</li>
<li><b>按给定补偿的前馈</b>：把给定量经前馈通道引入，使输出加快跟踪给定（速度误差补偿）。</li>
<li><b>按扰动补偿的前馈</b>：扰动可测时，直接按扰动设计前馈通道，在扰动影响输出之前抵消它，<b>不改变闭环特征方程</b>，不影响稳定性。</li>
<li>“开环控制精度一定高于闭环”“闭环系统一定稳定”“闭环系统一定比开环快”——全部错误。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>判断闭环的关键不是“是否使用电子元件”，而是“是否存在把被控量引回到输入端的<b>反馈通道且按偏差控制</b>”。</li>
<li>闭环能抑制扰动，但不能抑制所有扰动（反馈回路外的扰动抑制能力弱），也不能“消除全部误差”。</li>
</ul></div>
'''),

dict(id="a2-1", chapter="第2章", title="微分方程与传递函数（拔高）",
lead="传递函数的定义、适用条件与零极点如何确定？由微分方程怎样写传递函数，由传递函数怎样反写微分方程？拉氏变换与终值定理怎样用来求稳态值？",
theory=r'''
<p class="kp-intro">拔高题对这里的考查更偏计算：给微分方程求传递函数、给传递函数反写微分方程、求零极点、用拉氏变换终值定理求稳态值，以及判断关于传递函数性质的各种说法。</p>
<h3>1. 传递函数的概念（必记）</h3>
<div class="formula-card"><div class="fc-title">定义与一般式</div><ul>
<li><b>定义</b>：线性定常系统在<b>零初始条件</b>下，输出拉氏变换与输入拉氏变换之比 <code>G(s)=C(s)/R(s)</code>。</li>
<li><b>一般式</b>：<code>G(s)=(b_m s^m+b_(m−1)s^(m−1)+…+b₀)/(a_n s^n+a_(n−1)s^(n−1)+…+a₀)</code>。</li>
<li><b>只取决于系统结构与参数</b>，与输入形式、初始条件无关；是 s 的有理分式；只适用于<b>线性定常</b>系统（零初始条件）。</li>
<li><b>零点</b>：分子多项式 <code>N(s)=0</code> 的根（使传递函数为零）；<b>极点</b>：分母多项式 <code>D(s)=0</code> 的根（使传递函数无穷大），即特征根；闭环系统的闭环极点就是 <code>1+G(s)H(s)=0</code> 的根。</li>
<li>若分子、分母有公因式，约分后的最简形式才反映真实的零极点（被约去的零极点对构成“偶极子”，不能参与对消后的零极点计数）。</li>
</ul></div>
<h3>2. 微分方程 ⇄ 传递函数</h3>
<div class="formula-card"><div class="fc-title">零初始条件下：d/dt → s，积分 → 1/s</div><ul>
<li><b>由微分方程写传递函数</b>：把 <code>c^(k)(t)</code> 换成 <code>s^k C(s)</code>、<code>r^(j)(t)</code> 换成 <code>s^j R(s)</code>，归并后求比值并约分。<br>例：<code>c″(t)+3c′(t)+2c(t)=r′(t)+3r(t)</code> → <code>Φ(s)=(s+3)/(s²+3s+2)</code>，零点 −3，极点 −1、−2。</li>
<li><b>由传递函数反写微分方程</b>：交叉相乘 <code>(s²+…+a₀)C(s)=(…+b₀)R(s)</code>，再逐项反变换。<br>例：<code>Φ(s)=(2s+1)/(s²+4s+3)</code> → <code>c″+4c′+3c=2r′+r</code>。</li>
<li>若传递函数含大于 1 的 s 最高次（非真分式），说明含微分环节，实际物理系统较少见。</li>
</ul></div>
<h3>3. 拉氏变换与终值定理</h3>
<div class="formula-card"><div class="fc-title">常用变换对与定理</div><ul>
<li><code>1(t) ↔ 1/s</code>；<code>t ↔ 1/s²</code>；<code>t²/2 ↔ 1/s³</code>；<code>δ(t) ↔ 1</code>；<code>e^(−at) ↔ 1/(s+a)</code>；<code>sin ωt ↔ ω/(s²+ω²)</code>。</li>
<li>零初始条件：<code>L{c′(t)}=sC(s)</code>，<code>L{c″(t)}=s²C(s)</code>。</li>
<li><b>终值定理</b>：<code>lim(t→∞) f(t)=lim(s→0) sF(s)</code>，使用前提是 <code>sF(s)</code> 的极点全部位于左半 s 平面（即系统稳定）。用传递函数求稳态值：<code>c(∞)=lim(s→0) s·Φ(s)·R(s)</code>。<br>例：<code>Φ(s)=3/(2s+1)</code>，单位阶跃 <code>R=1/s</code>：<code>c(∞)=lim(s→0) s·3/(2s+1)·1/s=3</code>。</li>
<li>若 <code>sF(s)</code> 含有右半平面极点或虚轴极点，终值定理不成立，时域极限可能发散或振荡无极限。</li>
</ul></div>
<h3>4. 常见概念判断题结论</h3>
<ul>
<li>传递函数只描述系统的输入输出关系，不反映系统内部中间变量的信息（现代控制的状态空间描述可反映）；同一传递函数可以对应不同的内部结构实现。</li>
<li>传递函数对非线性系统、时变系统不适用；“非线性系统可以用叠加原理”错误。</li>
<li>传递函数的分母=0 为特征方程；特征方程只由系统结构与参数决定，与输入无关。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>零点是<b>分子</b>根，极点是<b>分母</b>根。</li>
<li>由传递函数写微分方程时，<code>2s+1</code> 对应 <code>2r′+r</code>，不要漏掉输入1阶导数项。</li>
<li>终值定理求稳态值前先确认系统稳定。</li>
</ul></div>
'''),

dict(id="a2-2", chapter="第2章", title="典型环节与方框图化简（拔高）",
lead="典型环节如何从传递函数中识别？串并联、反馈、引出点与比较点移动怎样化简？含局部反馈或交叉回路时怎样一步步求总传递函数？",
theory=r'''
<p class="kp-intro">拔高题在这里以计算为主：给一张由多个环节组成的方框图，求总传递函数或特定通道的传递函数。核心是先把局部回路化掉、再移动引出点解除交叉，最后用串并联与反馈公式。</p>
<h3>1. 典型环节的识别</h3>
<div class="formula-card"><div class="fc-title">由形式认环节</div><ul>
<li><code>K</code> → 比例；<code>K/s</code> 或 <code>1/(Ts)</code> → 积分；<code>K/(Ts+1)</code> → 惯性；<code>K(τs+1)</code> → 一阶微分（比例微分）；<code>Ks</code> → 理想微分；<code>K/[T²s²+2ζTs+1]</code> → 振荡；<code>e^(−τs)</code> → 纯延迟。</li>
<li>复杂表达式分解为典型环节的乘积：如 <code>G(s)=10/[s(0.5s+1)]</code> = 比例 10 × 积分 1/s × 惯性 1/(0.5s+1)；<code>G(s)=20/[(2s+1)(0.2s+1)]</code> = 比例 20 × 惯性 1/(2s+1) × 惯性 1/(0.2s+1)。</li>
</ul></div>
<h3>2. 方框图等效变换规则</h3>
<div class="formula-card"><div class="fc-title">三类基本连接 + 两类移动</div><ul>
<li><b>串联</b>（中间无引出分支）：<code>G=G₁G₂</code>。</li>
<li><b>并联</b>（同一输入、输出相加/相减）：<code>G=G₁±G₂</code>。</li>
<li><b>反馈</b>：前向 <code>G</code>、反馈 <code>H</code>，负反馈 <code>Φ=G/(1+GH)</code>，正反馈 <code>Φ=G/(1−GH)</code>。反馈通道若串联有 <code>H₁H₂</code>，则 <code>H=H₁H₂</code>。</li>
<li><b>比较点移动</b>：比较点从某环节<b>之后</b>移到<b>之前</b>，该支路信号要乘以该环节的传递函数；从之前移到之后要除以该环节传递函数。（例如把比较点从 <code>G</code> 之后移到之前，被比较的支路串入 <code>G</code>，即乘 G。）</li>
<li><b>引出点移动</b>：引出点从某环节<b>之前</b>移到<b>之后</b>，所引出的信号要乘以该环节传递函数；从之后移到之前要除以该环节。（例如引出点从 <code>G</code> 之前移到之后，引出支路串入 <code>G</code>，信号乘 G。）</li>
<li><b>注意</b>：移动时只能移动比较点或引出点，不能把比较点和引出点互相交换；引出点不能移到比较点前面“合并”成同一节点（除非按规则加补偿环节）。</li>
</ul></div>
<h3>3. 化简步骤（解题模板）</h3>
<ol class="step-list">
<li>观察有无<b>局部反馈回路</b>（内回路），若有先用 <code>G/(1+GH)</code> 化成等效环节。</li>
<li>若回路交叉（引出点在比较点之前且互相穿越），移动引出点或比较点使其解开；移动后检查支路是否需乘/除环节。</li>
<li>用串联合并、并联合并由内向外逐级化简。</li>
<li>最后连同主反馈用 <code>Φ=G/(1+GH)</code>，分子分母同乘公分母化为最简有理分式。</li>
</ol>
<div class="formula-card"><div class="fc-title">数值示例</div><ul>
<li>前向 <code>G₁=10</code> 串联 <code>G₂=1/(s+2)</code>，反馈 <code>H=2</code>（负反馈）：<code>Φ=［10/(s+2)］/［1+20/(s+2)］=10/(s+22)</code>。</li>
<li>并联 <code>G₁=1/s</code> 与 <code>G₂=2</code> 相加：<code>G=(1+2s)/s</code>。</li>
<li>内回路：<code>G=4</code>，反馈 <code>H=0.5</code> 负反馈 → 等效 <code>4/(1+2)=4/3</code>；再与外环节串联相乘。</li>
</ul></div>
<h3>4. 信号流图与梅森公式（补充）</h3>
<ul>
<li><code>P=(1/Δ)ΣP_kΔ_k</code>，<code>Δ=1−ΣL_a+ΣL_aL_b−…</code>（<code>L_aL_b</code> 只取互不接触回路乘积）。</li>
<li>例：单位负反馈系统前向通道 <code>G=K/[s(s+1)(s+2)]</code> 仅一条前向通路 <code>P₁=G</code>，一个回路 <code>L₁=−G</code>，<code>Δ=1+G</code>，<code>Δ₁=1</code>，<code>Φ=G/(1+G)</code>。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>反馈公式分母是 <code>1+GH</code>（负反馈），分子是前向通道 <code>G</code>，不要写成 <code>GH</code>。</li>
<li>移动引出点时乘/除 <code>G</code> 的方向别弄反：“从<b>前</b>移到<b>后</b>”要“<b>乘</b> G”；“从后移到前”要“除以 G”。</li>
<li>并联是<b>代数和</b>，不是乘积。</li>
</ul></div>
'''),

dict(id="a3-1", chapter="第3章", title="一阶系统的时域响应与参数",
lead="一阶系统的阶跃响应、脉冲响应、初始斜率、稳态值、调节时间、带宽分别怎么算？由响应曲线怎样反求时间常数 T 与传递函数？",
theory=r'''
<p class="kp-intro">拔高题对一阶系统要求会“由响应反推参数”：给曲线读数值、写传递函数、算单位脉冲/阶跃响应、算调节时间。</p>
<h3>1. 标准形式与三个基本量</h3>
<div class="formula-card"><div class="fc-title">Φ(s) = K/(Ts+1)</div><ul>
<li>直流增益（稳态值）：对单位阶跃，<code>c(∞)=K</code>；时间常数 <code>T</code>；极点 <code>s=−1/T</code>。</li>
<li>单位阶跃响应：<code>c(t)=K(1−e^(−t/T))</code>；初始值 <code>c(0⁺)=0</code>，初始斜率 <code>c′(0⁺)=K/T</code>。</li>
<li>单位脉冲响应：<code>g(t)=(K/T)e^(−t/T)</code>，初始值 <code>K/T</code>，单调指数衰减，时间常数同样为 T。</li>
<li>时间常数 T：阶跃响应上升到稳态值 <b>63.2%</b> 所需的时间；<code>t=2T</code> 时 86.5%；<code>t=3T</code> 时 95%；<code>t=4T</code> 时 98.2%。</li>
<li>调节时间：<code>t_s(±5%)=3T</code>，<code>t_s(±2%)=4T</code>；延迟时间 <code>t_d≈0.69T</code>（升到 50%）；带宽 <code>ω_b=1/T</code>。</li>
</ul></div>
<h3>2. 由传递函数读参数、由响应反求传递函数</h3>
<ol class="step-list">
<li>先化成尾 1 标准形：<code>G(s)=4/(0.5s+2)=2/(0.25s+1)</code> → <code>K=2</code>，<code>T=0.25</code>。</li>
<li>由阶跃响应稳态值定 K，由 <code>c(t)=K(1−e^(−t/T))</code> 在某时刻的值求 T：例如 <code>c(1)=0.632K</code> → <code>T=1</code>；若 <code>c(2)=0.632K</code> → <code>T=2</code>。</li>
<li>由初始斜率 <code>c′(0⁺)=K/T</code> 求 T；初始切线交稳态值水平线于 <code>t=T</code>。</li>
<li>给定 <code>t_s</code> 要求：<code>T=t_s/3</code>（±5%）或 <code>t_s/4</code>（±2%），从而定带宽与极点。</li>
</ol>
<h3>3. 参数变化的影响</h3>
<ul>
<li>T 越小：响应越快、<code>t_s</code> 越小、带宽越宽、极点离虚轴越远；阶跃稳态值不变（一阶单位反馈阶跃无稳态误差）。</li>
<li>K 越大：阶跃响应的稳态值 K 越大、初始斜率 K/T 越大，但对标准一阶单位负反馈形式 <code>1/(Ts+1)</code> 不存在增益不稳定的问题。</li>
<li>一阶系统阶跃响应<b>单调无超调</b>，脉冲响应指数衰减，二者不要混淆（“脉冲响应越来越小、收敛到 0”正确）。</li>
</ul>
<div class="formula-card"><div class="fc-title">小例题</div><ul>
<li><code>Φ=5/(0.2s+1)</code>：K=5，T=0.2，<code>t_s(2%)=0.8 s</code>，<code>ω_b=5 rad/s</code>，单位阶跃 <code>c(∞)=5</code>。</li>
<li>单位阶跃响应 <code>c(t)=2(1−e^(−5t))</code>：<code>K=2</code>，<code>T=0.2</code>，<code>Φ(s)=2/(0.2s+1)</code>。</li>
<li>单位脉冲响应 <code>g(t)=10e^(−5t)</code>：<code>K/T=10</code>，<code>1/T=5</code> → <code>T=0.2</code>，<code>K=2</code>，<code>Φ=2/(0.2s+1)</code>。</li>
</ul></div>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>先化成尾 1 形式再读 T：<code>4s+2</code> 对应 <code>T=0.5</code>，不是 4 或 2。</li>
<li>一阶系统的脉冲响应是衰减的指数函数，不是阶跃那样的上升曲线。</li>
<li>阶跃响应上升到 63.2% 的时间是 T，升到 95% 是 3T，升到 98% 是 4T。</li>
</ul></div>
'''),

dict(id="a3-2", chapter="第3章", title="二阶系统的数学模型与阻尼状态",
lead="怎样从闭环传递函数读出 ζ 和 ωn、写出极点？ζ 取不同值时响应是什么形态？闭环极点位置与响应速度、超调有什么关系？",
theory=r'''
<p class="kp-intro">二阶系统的一切结论都从标准式 <code>Φ(s)=ω_n²/(s²+2ζω_n s+ω_n²)</code> 出发。拔高题常先把传递函数化成标准式，再考参数、极点、阻尼状态和定性结论。</p>
<h3>1. 由传递函数读参数</h3>
<div class="formula-card"><div class="fc-title">对照系数</div><ul>
<li>分母 <code>s²+as+b</code> → <code>ω_n=√b</code>，<code>ζ=a/(2√b)</code>，<code>ω_d=ω_n√(1−ζ²)=√(b−a²/4)</code>（0&lt;ζ&lt;1）。</li>
<li>例：<code>Φ(s)=1/(s²+2s+2)</code>：<code>ω_n=√2≈1.414</code>，<code>ζ=2/(2√2)=0.707</code>，<code>ω_d=1</code>，极点为 <code>−1±j</code>。</li>
<li>例：<code>Φ(s)=25/(s²+6s+25)</code>：<code>ω_n=5</code>，<code>ζ=6/10=0.6</code>，<code>ω_d=4</code>，极点 <code>−3±j4</code>。</li>
<li>例：<code>Φ(s)=9/(s²+9s+9)</code>：<code>ω_n=3</code>，<code>ζ=9/6=1.5</code>（过阻尼），两不等负实根。</li>
<li>例：<code>Φ(s)=4/(s²+4)</code>：<code>ω_n=2</code>，<code>ζ=0</code>（无阻尼），极点为 <code>±j2</code>。</li>
<li>开环传递函数含积分环节时，将其化为 <code>Φ(s)=G/(1+G)</code> 后再对照标准式。例如 <code>G=4/[s(s+1)]</code> → <code>Φ=4/(s²+s+4)</code>：<code>ω_n=2</code>，<code>ζ=1/(2×2)=0.25</code>。</li>
</ul></div>
<h3>2. 阻尼状态与响应形态（单位阶跃）</h3>
<div class="formula-card"><div class="fc-title">ζ 的五种取值</div><ul>
<li><code>ζ=0</code>：无阻尼，极点 ±jω_n，响应<b>等幅振荡</b>，频率 ω_n，超调量 100%。</li>
<li><code>0&lt;ζ&lt;1</code>：欠阻尼，共轭复极点 <code>−ζω_n±jω_d</code>，响应衰减振荡，有超调。</li>
<li><code>ζ=1</code>：临界阻尼，二重实根 <code>−ω_n</code>，响应 <code>c(t)=1−(1+ω_n t)e^(−ω_n t)</code>，单调上升无超调。</li>
<li><code>ζ&gt;1</code>：过阻尼，两不等负实根，响应为两个指数项之和，单调上升无超调，比临界阻尼慢。</li>
<li><code>ζ&lt;0</code>：负阻尼，极点实部为正，响应发散（不稳定）。</li>
</ul></div>
<h3>3. 极点分布与响应特性</h3>
<ul>
<li><b>实部 −ζω_n</b> 决定包络线衰减快慢（<code>e^(−ζω_n t)</code>）；实部离虚轴越远，衰减越快、调节时间越短。</li>
<li><b>虚部 ±ω_d</b> 决定振荡快慢：<code>ω_d</code> 越大，阻尼振荡频率越高，峰值时间 <code>t_p=π/ω_d</code> 越短。</li>
<li><b>ζ 固定时 ω_n 增大</b>：极点离原点成比例变远，响应成比例加快，超调量不变。</li>
<li><b>ω_n 固定时 ζ 增大（欠阻尼范围）</b>：超调量减小、振荡减弱，但响应变慢（<code>t_p</code> 增大、<code>t_s</code> 总体也往往增大）。</li>
<li><b>闭环极点全在左半平面且具有负实部</b>是稳定的标志；<code>ζ&gt;0</code> 且 <code>ω_n&gt;0</code> 时二阶系统稳定。</li>
<li><b>高阶系统的主导极点</b>：距虚轴最近（实部绝对值最小）、附近无零点的极点对响应起主导作用，可近似成二阶（一对共轭复极点）或一阶（一个实极点）系统来估算性能。</li>
<li><b>闭环零点</b>：会使超调增大、上升加快（零点越靠近虚轴影响越明显）；极点越靠近虚轴影响越大。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>读 <code>ζ</code> 时公式是 <code>a/(2√b)</code>，不是 <code>a/2</code> 也不是 <code>a/b</code>。</li>
<li>临界阻尼 ζ=1 与无阻尼 ζ=0 的响应完全不同：一个单调无超调，一个等幅振荡。</li>
<li>“ζ 越大系统响应越快”在欠阻尼范围是错的。</li>
</ul></div>
'''),

dict(id="a3-3", chapter="第3章", title="二阶系统动态性能指标的计算",
lead="tr、tp、ts、σ%、振荡次数 N 的公式与用法？已知性能指标怎样反求 ζ、ωn？由闭环传递函数怎样判断有没有超调、超调多大、多快到达峰值？",
theory=r'''
<p class="kp-intro">这是拔高题和模拟卷中计算密度最高的知识点。所有公式默认：<b>欠阻尼（0&lt;ζ&lt;1）二阶系统、单位阶跃输入、无闭环零点</b>。</p>
<h3>1. 公式总表</h3>
<div class="formula-card"><div class="fc-title">ω_d = ω_n√(1−ζ²)</div><ul>
<li>上升时间：<code>t_r=(π−β)/ω_d</code>，<code>β=arccos ζ</code>（弧度）。</li>
<li>峰值时间：<code>t_p=π/ω_d</code>。</li>
<li>超调量：<code>σ%=e^(−ζπ/√(1−ζ²))×100%</code>（公式直接由 ζ 决定；ζ 与时间常数 T 等系统参数都会影响超调量）。</li>
<li>调节时间：<code>t_s(2%)≈4/(ζω_n)</code>，<code>t_s(5%)≈3/(ζω_n)</code>。</li>
<li>振荡次数：<code>N≈1.5√(1−ζ²)/ζ</code>（按 2% 误差带，约等于 <code>t_s/(2t_p)</code> 的一半；考试若给公式按题目）。</li>
<li>峰值 <code>c(t_p)=1+e^(−ζπ/√(1−ζ²))</code>；<code>c(t_p)=1+σ%</code>。</li>
<li>阻尼振荡频率 <code>ω_d=ω_n√(1−ζ²)</code>；角频率越大振荡越快。</li>
</ul></div>
<h3>2. 常用数值表（背下来省时间）</h3>
<div class="formula-card"><div class="fc-title">ζ → σ%</div><ul>
<li>ζ=0.9：≈0.15%；0.8：≈1.5%；0.707：≈4.3%；0.6：≈9.5%；0.5：≈16.3%；0.4：≈25.4%；0.3：≈37.2%；0.2：≈52.7%；0.1：≈72.9%。</li>
<li>“σ%≤5%”对应 <code>ζ≥0.69</code>；“σ%=4.3%”时 <code>ζ=0.707</code>；<code>ζ=0.6</code> 时 <code>σ%≈9.5%</code>；ζ=0.5 时 <code>σ%=16.3%</code>。</li>
</ul></div>
<h3>3. 正向计算示例</h3>
<ol class="step-list">
<li><code>Φ(s)=25/(s²+6s+25)</code>：<code>ω_n=5</code>，<code>ζ=0.6</code>，<code>ω_d=4</code>。
<ul>
<li><code>t_p=π/4≈0.785 s</code>；<code>σ%=e^(−0.6π/0.8)=e^(−2.356)=9.5%</code>；<code>t_s(2%)=4/(0.6×5)=1.33 s</code>；<code>t_s(5%)=1.0 s</code>；<code>t_r=(π−arccos0.6)/4=(3.1416−0.9273)/4≈0.554 s</code>。</li>
</ul></li>
<li><code>Φ(s)=16/(s²+4s+16)</code>：<code>ω_n=4</code>，<code>ζ=0.5</code>，<code>ω_d=4√0.75=3.464</code>。
<ul><li><code>σ%=16.3%</code>；<code>t_p=π/3.464=0.907 s</code>；<code>t_s(2%)=4/(0.5×4)=2 s</code>；<code>t_s(5%)=1.5 s</code>。</li></ul></li>
<li><code>G=10/[s(s+2)]</code> 单位负反馈：<code>Φ=10/(s²+2s+10)</code>，<code>ω_n=√10=3.16</code>，<code>ζ=2/(2×3.16)=0.316</code>。
<ul><li><code>ω_d=3</code>；<code>t_p=π/3=1.047 s</code>；<code>σ%=e^(−0.316π/0.949)≈35.1%</code>；<code>t_s(5%)=3/(0.316×3.162)=3.0 s</code>。</li></ul></li>
</ol>
<h3>4. 反向计算（由指标求参数）</h3>
<div class="formula-card"><div class="fc-title">反求套路</div><ul>
<li>由 <code>σ%</code> 求 ζ：<code>ζ=［ln(100/σ)］/√［π²+ln²(100/σ)］</code>（σ 用百分数数值）。如 σ%=16.3% → ln(100/16.3)=1.813 → ζ=1.813/√(9.87+3.29)=0.5。σ%=4.3% → ζ≈0.707。</li>
<li>由 <code>t_p</code> 与 ζ 求 ω_n：<code>ω_n=π/(t_p√(1−ζ²))</code>。</li>
<li>由 <code>t_s</code> 与 ζ 求 ω_n：<code>ω_n=4/(ζ t_s)</code>（2% 误差带）。</li>
<li>由 <code>t_r</code> 与 ζ：<code>ω_n=(π−arccosζ)/(t_r√(1−ζ²))</code>。</li>
<li>已知 <code>σ%=9.5%</code>：解得 ζ=0.6；若同时 <code>t_p=0.785 s</code> → <code>ω_d=4</code> → <code>ω_n=5</code>，<code>Φ=25/(s²+6s+25)</code>。</li>
</ul></div>
<h3>5. 结论型判断</h3>
<ul>
<li>超调量公式直接取决于 ζ，与 ω_n 无关；调整 ω_n 只改变快慢。典型二阶系统中时间常数 T 会改变等效阻尼比，因此也是影响超调量的参数（低难度第 44 题选 AC）。</li>
<li>ζ 增大（欠阻尼段）：σ% 减小、t_p 增大、t_s（近似式 4/(ζω_n)）减小——注意近似式给出的 ts 随 ζ 增大是减小的，但严格曲线在 ζ→1 附近会变慢；考试按近似公式答题。</li>
<li>闭环传递函数分子上若多一个零点，超调会增大、响应加快，上述公式不再直接适用。</li>
<li>二阶系统动态性能指标：上升时间、峰值时间、超调量、调节时间（稳态误差不算动态指标）。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li><code>ζ=0.6</code> 对应 σ%≈9.5%，<code>ζ=0.5</code> 才是 16.3%，别套错；<code>ζ=0.707</code> 对应 4.3%。</li>
<li>公式里的指数是 <code>−ζπ/√(1−ζ²)</code>，括号内分母是 √(1−ζ²) 而不是 (1−ζ²)。</li>
<li>先确认是欠阻尼（0&lt;ζ&lt;1）才能用这套公式；过阻尼、临界阻尼套用就错。</li>
</ul></div>
'''),

dict(id="a3-4", chapter="第3章", title="稳定性与劳斯判据（拔高）",
lead="线性系统稳定的充要条件与必要条件？参数 K 的稳定范围怎样求？劳斯表出现零或全零行怎么处理？临界稳定时的等幅振荡频率怎样求？",
theory=r'''
<p class="kp-intro">拔高题把劳斯判据用于含参数的 3～4 阶系统：求使闭环稳定的 K 范围、临界 K 与等幅振荡频率、判断结构不稳定，以及概念辨析。</p>
<h3>1. 稳定性基础</h3>
<ul>
<li><b>定义</b>：系统受扰偏离平衡后，扰动消失能自动恢复到原平衡状态（渐近稳定）。</li>
<li><b>线性定常连续系统稳定的充要条件</b>：<b>闭环特征方程的所有根（闭环极点）都位于 s 左半平面</b>（实部为负）。若存在右半平面根 → 不稳定；若有纯虚根（且其余在左半平面）→ 临界稳定。</li>
<li><b>必要条件</b>：特征方程各项系数同号且均不为 0（全部 &gt;0）。缺项、变号、系数为 0 → 必不稳定。</li>
<li><b>稳定性是系统的固有属性</b>，只由系统结构与参数决定，与输入大小、初始条件（线性系统）无关；<b>闭环稳定性</b>由闭环极点决定，开环稳定不代表闭环稳定，开环不稳定也可以通过反馈使闭环稳定。</li>
<li><b>二阶系统</b> <code>s²+a₁s+a₀=0</code>：系数全正即稳定（劳斯表第一列 a₁、a₀ 全正）。<b>三阶</b> <code>s³+a₂s²+a₁s+a₀=0</code>：需 <code>a₂a₁&gt;a₀</code>。</li>
</ul>
<h3>2. 劳斯表与参数范围</h3>
<div class="formula-card"><div class="fc-title">三阶系统：s³ + a₂s² + a₁s + a₀ = 0</div><ul>
<li>劳斯表：<code>s³: 1, a₁</code>；<code>s²: a₂, a₀</code>；<code>s¹: (a₂a₁−a₀)/a₂</code>；<code>s⁰: a₀</code>。</li>
<li>稳定条件（全部系数正且 <code>a₂a₁&gt;a₀</code>）。临界条件 <code>a₂a₁=a₀</code>，对应一对纯虚根，由辅助方程 <code>a₂s²+a₀=0</code> 得等幅振荡频率 <code>ω=√(a₀/a₂)=√a₁</code>。</li>
<li>例：单位负反馈 <code>G=K/[s(s+1)(s+2)]</code>：<code>1+G=0 → s³+3s²+2s+K=0</code> → 稳定条件 <code>K&gt;0</code> 且 <code>3×2&gt;K</code> → <code>0&lt;K&lt;6</code>；临界 <code>K=6</code>，<code>ω=√2≈1.414</code>。</li>
<li>例：<code>s³+4s²+6s+K=0</code>：<code>K&lt;24</code> 且 K&gt;0；临界 K=24，<code>ω=√6≈2.449</code>。</li>
<li>例：<code>G=K(s+1)/[s(s−1)(s+2)]</code>（开环不稳定）→ <code>s³+s²+(K−2)s+K=0</code>：系数全正需 K&gt;2；稳定条件 <code>1×(K−2)&gt;K</code> 不成立 → 对任何 K 都不稳定（结构不稳定）。</li>
</ul></div>
<div class="formula-card"><div class="fc-title">四阶系统示例</div><ul>
<li><code>s⁴+2s³+3s²+4s+K=0</code>：劳斯表第一列为 <code>1, 2, 1, 4−2K, K</code>。计算：<code>s⁴</code> 行 <code>1, 3, K</code>；<code>s³</code> 行 <code>2, 4</code>；<code>s²</code> 行 <code>(2×3−1×4)/2=1</code>，<code>(2×K−1×0)/2=K</code>；<code>s¹</code> 行 <code>(1×4−2×K)/1=4−2K</code>；<code>s⁰</code> 行 <code>K</code>。全正要求 <code>K&gt;0</code> 且 <code>4−2K&gt;0</code> → <code>0&lt;K&lt;2</code>；临界 <code>K=2</code>，由 <code>s²</code> 行辅助方程 <code>s²+2=0</code> 得 <code>ω=√2</code>。</li>
<li>四阶系统 <code>s⁴+a₃s³+a₂s²+a₁s+a₀=0</code> 的稳定条件可由劳斯表第一列全部大于 0 得到；<b>不能</b>只看系数全正。</li>
</ul></div>
<h3>3. 劳斯表的特殊情形</h3>
<ul>
<li><b>第一列出现 0（其余不全为 0）</b>：说明存在纯虚根或右根 → <b>系统不稳定</b>（或临界）；判号时用 <code>ε→0⁺</code> 代替 0 继续计算，或直接判定不稳定。</li>
<li><b>某行全为 0</b>：说明存在关于原点对称的根（一对纯虚根或大小相等符号相反的实根）→ 临界/不稳定；用上一行的系数构造<b>辅助方程</b>，对辅助方程求导后的系数作为该行继续列劳斯表，并由辅助方程解对称根。</li>
<li>“劳斯表第一列元素符号改变的次数等于特征方程在 s <b>右</b>半平面的根的个数”，也等于闭环不稳定极点数。</li>
<li><b>临界稳定</b>：特征根中出现纯虚根（一对），其余全在左半平面 → 响应为等幅振荡（临界稳定不是稳定也不是发散）。</li>
</ul>
<h3>4. 方法归属辨析</h3>
<ul>
<li>劳斯判据——<b>时域（代数）</b>判据；Nyquist 判据、Bode 图/稳定裕度——<b>频域</b>判据；根轨迹法——<b>s 平面参数域</b>方法；描述函数法——<b>非线性</b>系统近似频域法。判断非线性系统稳定性可用描述函数法（近似）、相平面法（一、二阶）、李雅普诺夫法（严格）。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>“特征方程系数全为正 → 系统稳定”只对一、二阶成立，三阶及以上不充分。</li>
<li>三阶临界 <code>K=a₂a₁</code>；等幅振荡频率用辅助方程求，不要用 <code>√a₂</code>。</li>
<li>劳斯表全零行表示有对称根，必须用辅助方程处理，不能直接跳过。</li>
</ul></div>
'''),

dict(id="a3-5", chapter="第3章", title="稳态误差与静态误差系数（拔高）",
lead="0 型、I 型、II 型系统的 Kp、Kv、Ka 怎么算？非单位反馈、扰动作用下、与阶跃+斜坡组合输入时稳态误差怎样叠加？怎样通过提高 K 或增加积分环节减小误差？",
theory=r'''
<p class="kp-intro">拔高题在稳态误差上会出“组合输入”“扰动输入”“参数变化后重新计算”三类题，但内核仍是：先判稳定，再定型别 v、求相应静态误差系数、套表、叠加。</p>
<h3>1. 误差定义与终值定理</h3>
<ul>
<li>误差 <code>e(t)=r(t)−b(t)</code>（<code>b</code> 为主反馈量，<code>b=Hc</code>）；单位负反馈时 <code>e=r−c</code>。</li>
<li><b>误差传递函数</b>：按误差取在比较点处 <code>e=r−b</code>（<code>b=Hc</code>）定义时，<code>E(s)=R(s)−H(s)C(s)</code>，可得 <code>Φ_e(s)=E(s)/R(s)=1/(1+G(s)H(s))</code>；单位负反馈 <code>H=1</code> 时退化为 <code>Φ_e=1/(1+G)</code>，即 <code>e=r−c</code>。若题目按输出端定义误差 <code>e=r−c</code> 而 <code>H≠1</code>，则 <code>Φ_e=1−Φ(s)</code>。做题时以题目指定为准。</li>
<li><code>e_ss=lim(s→0) sΦ_e(s)R(s)</code>，<b>前提是闭环系统稳定</b>。</li>
</ul>
<h3>2. 静态误差系数与查表</h3>
<div class="formula-card"><div class="fc-title">开环传递函数尾 1 标准形 G(s)H(s)=K∏(τs+1)/［s^v∏(Ts+1)］</div><ul>
<li><code>K_p=lim(s→0) GH</code>；<code>K_v=lim(s→0) sGH</code>；<code>K_a=lim(s→0) s²GH</code>。</li>
<li><b>0 型</b>：<code>K_p=K</code>，<code>K_v=K_a=0</code>；<code>e_ss(阶跃)=R₀/(1+K)</code>，<code>e_ss(斜坡)=∞</code>，<code>e_ss(抛物线)=∞</code>。</li>
<li><b>I 型</b>：<code>K_p=∞</code>，<code>K_v=K</code>，<code>K_a=0</code>；<code>e_ss(阶跃)=0</code>，<code>e_ss(斜坡)=v₀/K</code>（对 <code>r=v₀t</code>），<code>e_ss(抛物线)=∞</code>。</li>
<li><b>II 型</b>：<code>K_p=K_v=∞</code>，<code>K_a=K</code>；<code>e_ss(阶跃)=0</code>，<code>e_ss(斜坡)=0</code>，<code>e_ss(抛物线)=a₀/K</code>（对 <code>r=a₀t²/2</code>）。</li>
<li>常用三句话：0 型看阶跃，I 型看斜坡，II 型看抛物线；其它∞或0。</li>
</ul></div>
<h3>3. 组合输入：叠加原理</h3>
<div class="formula-card"><div class="fc-title">r(t)=R₀·1(t)+v₀ t+… 的稳态误差 = 各项误差之和</div><ul>
<li>单位负反馈开环 <code>G=K/[s(Ts+1)]</code>（I 型，K_v=K）：输入 <code>r(t)=1+t</code> → 阶跃误差 0，斜坡误差 <code>1/K</code>，总 <code>e_ss=1/K</code>。若 <code>r(t)=2+3t</code> → <code>e_ss=0+3/K=3/K</code>。</li>
<li>0 型系统 <code>G=K/[(T₁s+1)(T₂s+1)]</code>，<code>r(t)=R₀</code>：<code>e_ss=R₀/(1+K)</code>；若同时含斜坡项则总误差 ∞。</li>
<li>II 型系统 <code>G=K/[s²(Ts+1)]</code>，<code>r(t)=1+t+2t²/2</code>：阶跃、斜坡误差为 0，抛物线误差 <code>2/K_a=2/K</code>。</li>
</ul></div>
<h3>4. 扰动作用下的稳态误差</h3>
<ul>
<li>扰动 <code>n(t)</code> 作用于系统某点，令给定 <code>r=0</code>，求 <code>e_n(∞)=lim(s→0) s·Φ_en(s)·N(s)</code>，其中 <code>Φ_en(s)</code> 为扰动到误差的传递函数（由结构图列写）。</li>
<li>例：扰动作用于积分环节之后（如对象输入端）<code>G₁=K₁</code> 在扰动前、<code>G₂=1/[s(Ts+1)]</code> 在扰动后，单位负反馈：<code>E(s)=−G₂N/(1+G₁G₂)</code>，阶跃扰动 <code>N=1/s</code>：<code>e_ss=lim s·［−G₂/(1+G₁G₂)］·1/s</code>。当 <code>G₂</code> 含积分环节时 <code>G₁G₂→∞</code>，<code>e_ss=−1/G₁</code>（能否为 0 取决于扰动前环节是否含积分）。</li>
<li>规律：扰动作用点<b>之前</b>的前向环节含积分环节 → 扰动稳态误差为 0；反馈通道内部的扰动可被抑制；扰动若在反馈之外则无法抑制。</li>
<li>减小扰动静态误差：增大扰动点之前的增益/积分环节。</li>
</ul>
<h3>5. 减小稳态误差的措施与权衡</h3>
<ul>
<li>增大开环增益 K：减小 <code>e_ss</code>（与 K 成反比），但会降低相角裕度、使超调增大、甚至不稳定 → 校正时常用滞后校正兼顾。</li>
<li>增加积分环节（提高型别 v）：消除对应阶次输入的误差，但引入 −90° 相移，稳定性变差，故型别一般不超过 II 型。</li>
<li>采用前馈（复合）控制：在不改变稳定性的前提下补偿给定/扰动，进一步减小甚至消除误差。</li>
<li>稳态误差与阻尼比 ζ、超调量 σ%、调节时间 t_s 无关；静态误差系数越大稳态误差越小。</li>
</ul>
<div class="tip-box"><div class="tb-title">易错提醒</div><ul>
<li>先化尾 1 标准形再读 K：<code>G=10/[s(s+5)]</code> → <code>K_v=10/5=2</code>，单位斜坡 <code>e_ss=0.5</code>，不是 0.1。</li>
<li>只有稳定系统才谈稳态误差；不稳定时终值定理不能随便用。</li>
<li>扰动稳态误差公式中若 <code>Φ_en</code> 的分子含 s 零点，阶跃扰动也可为 0；按公式算，不要凭印象。</li>
</ul></div>
'''),
]