<h2>Hey 👋, I'm <a href="https://d9f0z96nghtsz.cloudfront.net/">Fouad Taher</a></h2>
<p>I'm a security researcher working on AI-integrated malware and LLM security, and a penetration tester and bug hunter. I'm completing a BSc in Information Technology and Computing at Arab Open University, in a dual award with The Open University. I also contribute as a member of the Student Council at AOU.</p>
<p><a href="https://d9f0z96nghtsz.cloudfront.net/"><img src="https://img.shields.io/badge/-d9f0z96nghtsz.cloudfront.net-4E69C8?style=flat-square&amp;labelColor=4E69C8&amp;logo=Firefox" alt="Website Badge"></a> <a href="https://medium.com/@fouadbehtaher"><img src="https://img.shields.io/badge/-@fouadbehtaher-14c767?style=flat-square&amp;labelColor=14c767&amp;logo=Medium" alt="Medium Badge"></a> <a href="https://www.linkedin.com/in/fouadbehtaher/"><img src="https://img.shields.io/badge/-@fouadbehtaher-0077B5?style=flat-square&amp;labelColor=0077B5&amp;logo=LinkedIn" alt="LinkedIn Badge"></a> <a href="#"><img src="https://img.shields.io/badge/-@Fouad%20Taher-1ED760?style=flat-square&amp;labelColor=fff&amp;logo=Spotify" alt="Spotify Badge"></a></p>
<h2>📄 Research</h2>
<ul>
<li><strong><a href="https://doi.org/10.5281/zenodo.24614854">When Malware Asks the Model</a></strong>: a survey of AI-integrated malware, with a VOLTA-AUTODOXER infostealer case study. Zenodo, Nov 2026. DOI 10.5281/zenodo.24614854 · <a href="https://orcid.org/0009-0007-8703-1449">ORCID 0009-0007-8703-1449</a> · <a href="https://scholar.google.com/citations?user=iTS-Y5wAAAAJ">Google Scholar</a></li>
<li><strong><a href="https://doi.org/10.5281/zenodo.24744561">EMBER2024 Challenge-Set Gap</a></strong>: how much a static PE malware classifier misses: 90.3% recall on ordinary test-period malware vs 41.6% on the challenge set at 1% FPR. <a href="https://github.com/fouadbehtaher/ember2024-challenge-gap">Code</a> · DOI 10.5281/zenodo.24744561</li>
</ul>
<p>🍌 Don't forget to get some Potassium 🍌</p>
<img align="right" src="https://media1.giphy.com/media/13HgwGsXF0aiGY/giphy.gif" />
<h2>⚡️ A Few Quick Facts</h2>
<ul>
<li>🔭 I’m currently working on <a href="https://github.com/fouadbehtaher/waff-app-new">WAF</a>.</li>
<li>🧐 Learning about <strong>serverless architectures</strong>, <strong>distributed systems</strong>, and a bit of <strong>ML</strong>.</li>
<li>👨‍💻 Most of my projects are available on <a href="https://github.com/fouadbehtaher/">Github</a>.</li>
<li>📝 I <del>regularly</del> write articles on <a href="https://d9f0z96nghtsz.cloudfront.net/">my site</a>.</li>
<li>💬 Ping me about <strong>react, koa, security, and cloud stuff</strong>.</li>
<li>📙 Check out my <a href="https://d9f0z96nghtsz.cloudfront.net/">resume</a>.</li>
<li>🎉 Fun Fact: 我也会讲中文。</li>
</ul>
<h2>🤝 Open Source Contributions</h2>
<h3>✅ Merged: <a href="https://github.com/msoedov/agentic_security">msoedov/agentic_security</a> (2,000+ ⭐) — Agentic LLM Vulnerability Scanner / AI red-teaming kit</h3>
<p><strong><a href="https://github.com/msoedov/agentic_security/pull/404">PR #404 — fix(http_spec): make LLMSpec.model_name always return a string</a></strong> · reviewed and merged by the maintainer on Nov 27, 2026 (<em>"LGTM, thx for the patch"</em>).</p>
<ul>
<li><strong>The find:</strong> while reading the scanner's request-handling code, <code>LLMSpec.model_name</code> was documented to return the request body's <code>model</code> field, or <code>"unknown"</code>. Two edge cases broke that contract: (1) a body that is valid JSON but not an object (<code>[1, 2]</code>, <code>"text"</code>, <code>null</code>) raised <code>AttributeError</code> on <code>.get</code> — the fuzzer only survived because a <code>getattr(..., "unknown")</code> happened to swallow it; (2) a non-string <code>model</code> (<code>null</code>, a number, a list, an object) was returned as-is, and a list or dict then reached <code>calculate_cost</code>, where <code>model not in PRICING</code> raised <code>TypeError: unhashable type</code>, crashing cost accounting mid-scan.</li>
<li><strong>The fix:</strong> <code>model_name</code> now returns <code>"unknown"</code> unless the body is a JSON object whose <code>model</code> is a non-empty string (+11/−2 lines, one behavior only).</li>
<li><strong>The proof:</strong> 14 new tests (13 parametrized edge cases plus a check that the result is safe to pass to <code>calculate_cost</code>); 10 of them fail against the original code and pass with the fix. Full suite: 538 passed, 2 skipped; <code>black</code> and <code>flake8</code> clean.</li>
</ul>
<h3>✅ Integrated: <a href="https://github.com/elementalsouls/Claude-BugHunter">elementalsouls/Claude-BugHunter</a> — bug-hunting skill library for Claude</h3>
<p><strong>Five pull requests</strong> — <a href="https://github.com/elementalsouls/Claude-BugHunter/pull/306">#306</a> (AI/LLM/MCP), <a href="https://github.com/elementalsouls/Claude-BugHunter/pull/307">#307</a> (CORS, NoSQLi, open redirect), <a href="https://github.com/elementalsouls/Claude-BugHunter/pull/309">#309</a> (host header, session, deserialization), <a href="https://github.com/elementalsouls/Claude-BugHunter/pull/310">#310</a> (XSS), <a href="https://github.com/elementalsouls/Claude-BugHunter/pull/311">#311</a> (8 more web classes) · integrated into <code>main</code> by the maintainer on Nov 29, 2026, with a <code>Co-authored-by: fouadbehtaher</code> credit on each commit (<code>5e5bd0f</code>, <code>11cfcfd</code>, <code>4105a65</code>, <code>c343792</code>, <code>daa0664</code>).</p>
<ul>
<li><strong>The find:</strong> the library's per-class <code>report_count</code> numbers were asserted, not backed. A count is only useful if a reader can click every report behind it.</li>
<li><strong>The work:</strong> I went class by class, tied each pattern library to published disclosures, and checked that every link resolves and actually matches its class. <code>hunt-llm-ai</code> was rebuilt with 21 cited AI/LLM/MCP disclosures plus AI-surface vocabulary in the class router. The project went from 433 unverified patterns to <strong>608 cited disclosures across 45 files</strong>.</li>
<li><strong>The correction:</strong> XSS was claimed at 174; only <strong>29</strong> could be traced to cited reports, so the count was cut to 29 (<a href="https://github.com/elementalsouls/Claude-BugHunter/pull/310">#310</a>). A smaller true number over a bigger unbacked one.</li>
<li><strong>The process fix:</strong> three classes can never satisfy the citation rule because their reports are not published standalone. I opened <a href="https://github.com/elementalsouls/Claude-BugHunter/issues/312">issue #312</a>, and its proposed "uncited" convention was adopted by the maintainer (implemented by <a href="https://github.com/elementalsouls/Claude-BugHunter/pull/313">#313</a> from another contributor).</li>
</ul>
<h3>🔍 More contributions in review</h3>
<ul>
<li><a href="https://github.com/elementalsouls/Claude-BugHunter/pull/317">elementalsouls/Claude-BugHunter #317</a> — grounds <code>hunt-k8s</code>, <code>hunt-cicd</code> and <code>hunt-sharepoint</code> with cited disclosures (608 → 633).</li>
<li><a href="https://github.com/NVIDIA/garak/pull/2534">NVIDIA/garak #2534</a> (10k ⭐ LLM vulnerability scanner) — new <code>lmrc.Misogyny</code> probe and detector.</li>
<li><a href="https://github.com/promptfoo/promptfoo/pull/12656">promptfoo/promptfoo #12656</a> — legal-vertical red team plugins.</li>
<li><a href="https://github.com/Skyscanner/cfripper/pull/483">Skyscanner/cfripper #483</a> — new <code>RDSInstancePubliclyAccessibleRule</code> flagging publicly accessible RDS databases (HIGH risk).</li>
<li><a href="https://github.com/cisco-ai-defense/mcp-scanner/pull/328">cisco-ai-defense/mcp-scanner #328</a> — detect instructions hidden by Unicode obfuscation before YARA rule matching.</li>
<li><a href="https://github.com/CERT-Polska/Artemis/pull/3506">CERT-Polska/Artemis #3506</a> — keep <code>www.&lt;domain&gt;</code> in the wildcard subdomain filter instead of a bare "www".</li>
<li><a href="https://github.com/projectdiscovery/nuclei-templates/pull/18132">projectdiscovery/nuclei-templates #18132</a> — detection template for CVE-2026-136716 (Drupal core exposed-installer access bypass).</li>
<li><a href="https://github.com/Monesgoda/AgntX-Hunter/pull/3">Monesgoda/AgntX-Hunter #3</a> — fix three fail-open bugs in scope gating, with unit tests.</li>
</ul>
<h2>🧪 Measured Security Projects</h2>
<ul>
<li><a href="https://github.com/fouadbehtaher/ai-waf/tree/main/benchmarks/payload_benchmark">ai-waf payload benchmark</a> — 1,174 public SecLists attack payloads and 1,400 benign requests. Recall 11.75% → 81.86% (81.0% on a held-out half) with 0 false positives after adding a payload normalizer. Public lists, signature-based rules, synthetic benign set.</li>
<li><a href="https://github.com/fouadbehtaher/Red_Wolf/tree/main/benchmarks/lab_benchmark">Red_Wolf lab benchmark</a> — 60 random local labs: 100% recall; precision 60% → 75% after fixing false positives on 200 responses that say "unauthorized". Synthetic lab.</li>
<li><a href="https://github.com/fouadbehtaher/security-labs">security-labs</a> — SSH brute-force log triage on the public Loghub sample, and a static crackme solver (50 of 50 generated variants). Practice labs, no malware samples.</li>
</ul>
<h2>✒️ Recent Posts</h2>
<p><a target="_blank" href="https://d9f0z96nghtsz.cloudfront.net/">Visit my website</a></p>
<h2>🚀 Some Tools I Use</h2>
<p align="left">
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/react/react-original-wordmark.svg" alt="react" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/angularjs/angularjs-original.svg" alt="angular-js" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/vuejs/vuejs-original.svg" alt="vue" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/bootstrap/bootstrap-plain.svg" alt="bootstrap" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/css3/css3-original-wordmark.svg" alt="css3" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/gulp/gulp-plain.svg" alt="gulp" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/java/java-original-wordmark.svg" alt="java" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/javascript/javascript-original.svg" alt="javascript" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/typescript/typescript-original.svg" alt="typescript" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/dot-net/dot-net-original.svg" alt=".NET" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/mongodb/mongodb-original.svg" alt="mongodb" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/mysql/mysql-original-wordmark.svg" alt="mysql" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/redis/redis-original-wordmark.svg" alt="redis" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/nodejs/nodejs-original-wordmark.svg" alt="nodejs" width="25" />
<img src="https://www.vectorlogo.zone/logos/springio/springio-icon.svg" alt="spring" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original-wordmark.svg" alt="python" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/nginx/nginx-original.svg" alt="nginx" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/cucumber/cucumber-plain.svg" alt="cucumber" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/heroku/heroku-plain.svg" alt="heroku" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/travis/travis-plain.svg" alt="travis" width="25" />
<img src="https://raw.githubusercontent.com/github/explore/80688e429a7d4ef2fca1e82350fe8e3517d3494d/topics/aws/aws.png" alt="aws" width="25" />
<img src="https://www.vectorlogo.zone/logos/google_cloud/google_cloud-icon.svg" alt="gcp" width="25" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/docker/docker-original.svg" alt="Docker" width="25" />
<img src="https://www.vectorlogo.zone/logos/kubernetes/kubernetes-icon.svg" alt="Kubernetes" width="25" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/go/go-original.svg" alt="Go" width="25" />
</p>
<img src="https://raw.githubusercontent.com/fouadbehtaher/fouadbehtaher/main/stats/github-stats.svg" alt="Fouad Beh Taher GitHub stats (auto-updated every 6 hours)" />
<p><a href="http://hits.dwyl.com/fouadbehtaher/fouadbehtaher/fouadbehtaher.svg?style=flat-square"><img src="https://hits.dwyl.com/fouadbehtaher/fouadbehtaher/fouadbehtaher.svg?style=flat-square" alt="HitCount"></a></p>
