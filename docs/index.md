---
layout: doc
title: Bingran Li
sidebar: false
aside: false
outline: false
lastUpdated: false
pageClass: academic-page
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="academic-profile">

<div class="profile-header">
  <div class="profile-info">
    <h1>Bingran Li <span class="cjk-name">李炳然</span></h1>
    <p>Hi! I'm a first-year Ph.D. student at <a href="https://www.cornell.edu/">Cornell</a>, working on reinforcement learning. I want agents that work like a great scientist or trader: building on strong priors while adapting quickly to a changing world. I work on the algorithms, architectures and environments that make this possible.</p>
    <p>Before Cornell, I studied mathematics at <a href="https://www.cuhk.edu.cn/en">CUHK-Shenzhen</a>, where I was advised by <a href="https://tomluo123.github.io/">Zhi-Quan (Tom) Luo</a> and <a href="https://ruoyus.github.io/">Ruoyu Sun</a>, and worked closely with <a href="https://zyushun.github.io/">Yushun Zhang</a>.</p>
    <p class="profile-links">
      <a href="mailto:bl839@cornell.edu">Email</a>
      <a href="https://github.com/bingran-li" target="_blank" rel="noopener">GitHub</a>
      <a href="https://x.com/BingranLI236364" target="_blank" rel="noopener">X</a>
      <a href="https://www.linkedin.com/in/bingran-li-6577ba305/" target="_blank" rel="noopener">LinkedIn</a>
      <a href="https://arxiv.org/search/?query=Bingran+Li&searchtype=author" target="_blank" rel="noopener">arXiv</a>
    </p>
  </div>
  <div class="profile-photo">
    <img :src="withBase('/photo_cornell_2026_green.jpg')" alt="Bingran Li" />
  </div>
</div>

## Research

<ul class="research-list">
  <li><strong>Reinforcement learning and decision-making.</strong></li>
  <li><strong>Continual learning and architectures.</strong> Dynamic memory with fast and slow components, updated at different timescales, as in attention, linear attention and nested learning: <a :href="withBase('/memory_slides_2025_11_29.pdf')" target="_blank">slides</a>.</li>
  <li><strong>Learning algorithms.</strong> Better optimizers for training large models, and why the ones we use today work: <a href="https://arxiv.org/abs/2603.02092" target="_blank">Adam without modification</a>, <a :href="withBase('/project6202.pdf')" target="_blank">non-diagonal preconditioners</a>.</li>
</ul>

## Publications

<div class="pub-card pub-card--wide">
  <a class="pub-media" :href="withBase('/demos/adam/index.html')" target="_blank" title="Open the interactive demo">
    <video autoplay muted loop playsinline preload="metadata" :poster="withBase('/demos/adam/adam-phase-poster.png')" aria-label="Left: the (β₁, β₂) regions where the paper proves divergence (red) and convergence (blue). Right: Adam's trajectory for β₂ = 0.2 (diverges) and β₂ = 1 − 10⁻⁷ (converges). Opens the interactive demo.">
      <source :src="withBase('/demos/adam/adam-phase.mp4')" type="video/mp4" />
      <source :src="withBase('/demos/adam/adam-phase.webm')" type="video/webm" />
    </video>
  </a>
  <div class="pub-info">
    <p class="pub-title"><a href="https://arxiv.org/abs/2603.02092" target="_blank">Adam Converges Without Any Modification On Update Rules</a></p>
    <p class="pub-authors">Yushun Zhang, <strong>Bingran Li</strong>, Congliang Chen, Zhi-Quan Luo, Ruoyu Sun</p>
    <p class="pub-venue"><em>Preprint</em>, 2026</p>
    <div class="pub-links">
      <a href="https://arxiv.org/abs/2603.02092" target="_blank">arXiv</a>
      <a href="https://arxiv.org/pdf/2603.02092" target="_blank">PDF</a>
      <a :href="withBase('/demos/adam/index.html')" target="_blank">interactive demo</a>
    </div>
  </div>
</div>

## Education

<ul class="compact-list">
  <li><span><a href="https://www.cornell.edu/">Cornell University</a>, Ph.D. in Operations Research</span> <span class="when">2026 – present</span></li>
  <li><span><a href="https://www.cuhk.edu.cn/en">The Chinese University of Hong Kong, Shenzhen</a>, B.Sc. in Mathematics, First Class Honours<span class="sub">Courses and research discussions with Tiefeng Jiang (stochastic processes), <a href="https://scholar.google.com/citations?user=DJ8Ep8YAAAAJ&hl=en">Yurii Nesterov</a> (convex optimization) and <a href="https://web.stanford.edu/~yyye/">Yinyu Ye</a> (optimization in AI).</span></span> <span class="when">2022 – 2026</span></li>
</ul>

## Talks & Notes

<div class="pub-card">
  <a class="pub-media" :href="withBase('/memory_slides_2025_11_29.pdf')" target="_blank"><img :src="withBase('/thumbs/memory_slides_2025_11_29.jpg')" alt="First slide" loading="lazy" /></a>
  <div class="pub-info">
    <p class="pub-title"><a :href="withBase('/memory_slides_2025_11_29.pdf')" target="_blank">Memory Problems in Sequence Modeling</a></p>
    <p class="pub-venue"><em>Group meeting talk</em>, Nov 2025</p>
    <p class="pub-desc">From softmax attention to linear attention via the kernel trick, and on to nested learning.</p>
  </div>
</div>

<div class="pub-card">
  <a class="pub-media" :href="withBase('/Analytic_Number_Theory_ReadingGroup_2025_2_11.pdf')" target="_blank"><img :src="withBase('/thumbs/Analytic_Number_Theory_ReadingGroup_2025_2_11.jpg')" alt="First slide" loading="lazy" /></a>
  <div class="pub-info">
    <p class="pub-title"><a :href="withBase('/Analytic_Number_Theory_ReadingGroup_2025_2_11.pdf')" target="_blank">Arithmetic Functions I: Elementary Theory</a></p>
    <p class="pub-venue"><em>Analytic number theory reading group</em>, Feb 2025</p>
    <p class="pub-desc">Based on A. J. Hildebrand's lecture notes on analytic number theory.</p>
  </div>
</div>

<div class="pub-card">
  <a class="pub-media" :href="withBase('/project6202.pdf')" target="_blank"><img :src="withBase('/thumbs/project6202.jpg')" alt="First page" loading="lazy" /></a>
  <div class="pub-info">
    <p class="pub-title"><a :href="withBase('/project6202.pdf')" target="_blank">Analyzing Non-diagonal Preconditioning Optimizers in Deep Learning</a></p>
    <p class="pub-venue"><em>Course project, DDA6202 Optimization in Machine Learning</em>, Dec 2024</p>
    <p class="pub-desc">Compares Adam-mini, Shampoo and SOAP on linear models, MLPs and Transformers, and proposes SOAP-mini.</p>
  </div>
</div>

<div class="pub-card">
  <a class="pub-media" :href="withBase('/concentration_2024_6_25.pdf')" target="_blank"><img :src="withBase('/thumbs/concentration_2024_6_25.jpg')" alt="First slide" loading="lazy" /></a>
  <div class="pub-info">
    <p class="pub-title"><a :href="withBase('/concentration_2024_6_25.pdf')" target="_blank">Concentration Inequalities: The Transportation Method</a></p>
    <p class="pub-venue"><em>Concentration inequalities reading group</em>, Jun 2024</p>
  </div>
</div>

<div class="pub-card">
  <a class="pub-media" :href="withBase('/MertonProblem.pdf')" target="_blank"><img :src="withBase('/thumbs/MertonProblem.jpg')" alt="First page" loading="lazy" /></a>
  <div class="pub-info">
    <p class="pub-title"><a :href="withBase('/MertonProblem.pdf')" target="_blank">Market-based Value-at-Risk Constraints in Hedge Funds</a></p>
    <p class="pub-venue"><em>Report</em></p>
    <p class="pub-desc">A Merton-type problem: the optimal portfolio of a hedge fund manager with S-shaped utility under a market-based VaR constraint, via the martingale method.</p>
  </div>
</div>

<div class="pub-card">
  <a class="pub-media" :href="withBase('/midreportBingranLi.pdf')" target="_blank"><img :src="withBase('/thumbs/midreportBingranLi.jpg')" alt="First page" loading="lazy" /></a>
  <div class="pub-info">
    <p class="pub-title"><a :href="withBase('/midreportBingranLi.pdf')" target="_blank">The Maximum Number of Approximately Orthogonal Unit Vectors in ℝ<sup>d</sup></a></p>
    <p class="pub-venue"><em>Report</em></p>
    <div class="pub-links">
      <a :href="withBase('/midreportBingranLi.pdf')" target="_blank">PDF</a>
      <a :href="withBase('/notes/Probability in Combinatorics.html')">notes</a>
    </div>
  </div>
</div>

<div class="pub-card">
  <a class="pub-media" :href="withBase('/slides_high_dim.pdf')" target="_blank"><img :src="withBase('/thumbs/slides_high_dim.jpg')" alt="First slide" loading="lazy" /></a>
  <div class="pub-info">
    <p class="pub-title"><a :href="withBase('/slides_high_dim.pdf')" target="_blank">High-Dimensional Space</a></p>
    <p class="pub-venue"><em>Slides</em></p>
    <p class="pub-desc">Based on Chapter 2 of Blum, Hopcroft and Kannan, <em>Foundations of Data Science</em>.</p>
  </div>
</div>

## Teaching

<ul class="compact-list">
  <li><span>MAT2001 Honours Ordinary Differential Equations, CUHK-Shenzhen</span> <span class="when">Fall 2024</span></li>
  <li><span>STA4001 Stochastic Processes, CUHK-Shenzhen</span> <span class="when">Spring 2025</span></li>
  <li><span>STA4001H Honours Stochastic Processes, CUHK-Shenzhen</span> <span class="when">Fall 2025</span></li>
</ul>

## Miscellaneous

Beyond mathematics, I find deep resonance in [philosophy](/inspiration/《哲学的问题》#哲学在做什么) (Nietzsche, [Russell](/inspiration/《哲学的问题》), Zhuangzi), classical music (Bach, Gould, Lang Lang), psychology (Jung), and dance (old school Hip-Hop). I love mathematics for its certainty — it gives definite answers and sharpens my thinking. Philosophy, on the other hand, is what I practice every day: questioning, doubting, and seeking meaning in an uncertain world. Mathematics disciplines the mind; philosophy sets it free.

</div>
