# Control library

Explore and filter all Kubescape controls by identifier, title, category, or severity.

<div class="ks-control-explorer" id="ks-control-explorer">
  <div class="ks-explorer-search-bar">
    <span class="ks-search-icon" aria-hidden="true">
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="11" cy="11" r="8"></circle>
        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
      </svg>
    </span>
    <input type="text" id="ks-control-search" placeholder="Search controls (e.g. root, RBAC, C-0013, secret, memory, ingress)..." autocomplete="off" spellcheck="false" aria-label="Search controls">
    <button type="button" id="ks-search-clear" class="ks-search-clear" aria-label="Clear search" style="display:none;">✕</button>
    <kbd class="ks-search-kbd">/</kbd>
  </div>
  <div class="ks-filter-group">
    <span class="ks-filter-label">Severity:</span>
    <div class="ks-filter-pills" id="ks-severity-filters">
      <button type="button" class="ks-pill active" data-filter="all">All</button>
      <button type="button" class="ks-pill ks-pill-critical" data-filter="critical"><span class="ks-dot ks-dot-critical"></span>Critical</button>
      <button type="button" class="ks-pill ks-pill-high" data-filter="high"><span class="ks-dot ks-dot-high"></span>High</button>
      <button type="button" class="ks-pill ks-pill-medium" data-filter="medium"><span class="ks-dot ks-dot-medium"></span>Medium</button>
      <button type="button" class="ks-pill ks-pill-low" data-filter="low"><span class="ks-dot ks-dot-low"></span>Low</button>
    </div>
  </div>
  <div class="ks-filter-group">
    <span class="ks-filter-label">Category:</span>
    <div class="ks-filter-pills" id="ks-category-filters">
      <button type="button" class="ks-pill active" data-cat="all">All</button>
      <button type="button" class="ks-pill" data-cat="container">Containers & Pods</button>
      <button type="button" class="ks-pill" data-cat="rbac">RBAC & Secrets</button>
      <button type="button" class="ks-pill" data-cat="network">Network & Ingress</button>
      <button type="button" class="ks-pill" data-cat="cluster">Cluster & Control Plane</button>
    </div>
  </div>
  <div class="ks-explorer-status">
    <span id="ks-controls-count">Loading controls...</span>
  </div>
</div>

<div class="ks-controls-grid" id="ks-controls-grid">

<!-- ks:controls:cards:start -->

  <div class="ks-control-card" data-id="C-0001" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0001/">C-0001</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0001/">Forbidden Container Registries</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0001" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0002" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0002/">C-0002</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0002/">Prevent containers from allowing command execution</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0002" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0004" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0004/">C-0004</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0004/">Resources memory limit and request</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0004" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0005" data-sev="critical" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0005/">C-0005</a>
      <span class="ks-badge ks-badge-critical">Critical</span>
    </div>
    <a class="ks-card-title" href="c-0005/">API server insecure port is enabled</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0005" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0007" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0007/">C-0007</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0007/">Roles with delete capabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0007" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0009" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0009/">C-0009</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0009/">Resource limits</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0009" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0012" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0012/">C-0012</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0012/">Applications credentials in configuration files</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0012" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0013" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0013/">C-0013</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0013/">Non-root containers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0013" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0014" data-sev="low" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0014/">C-0014</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0014/">Access Kubernetes dashboard</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0014" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0015" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0015/">C-0015</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0015/">List Kubernetes secrets</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0015" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0016" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0016/">C-0016</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0016/">Allow privilege escalation</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0016" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0017" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0017/">C-0017</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0017/">Immutable container filesystem</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0017" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0018" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0018/">C-0018</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0018/">Configured readiness probe</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0018" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0020" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0020/">C-0020</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0020/">Mount service principal</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0020" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0021" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0021/">C-0021</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0021/">Exposed sensitive interfaces</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0021" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0026" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0026/">C-0026</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0026/">Kubernetes CronJob</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0026" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0030" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0030/">C-0030</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0030/">Ingress and Egress blocked</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0030" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0031" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0031/">C-0031</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0031/">Delete Kubernetes events</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0031" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0034" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0034/">C-0034</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0034/">Automatic mapping of service account</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0034" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0035" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0035/">C-0035</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0035/">Administrative Roles</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0035" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0036" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0036/">C-0036</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0036/">Validate admission controller (validating)</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0036" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0037" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0037/">C-0037</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0037/">CoreDNS poisoning</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0037" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0038" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0038/">C-0038</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0038/">Host PID/IPC privileges</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0038" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0039" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0039/">C-0039</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0039/">Validate admission controller (mutating)</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0039" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0041" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0041/">C-0041</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0041/">HostNetwork access</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0041" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0042" data-sev="low" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0042/">C-0042</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0042/">SSH server running inside container</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0042" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0044" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0044/">C-0044</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0044/">Container hostPort</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0044" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0045" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0045/">C-0045</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0045/">Writable hostPath mount</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0045" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0046" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0046/">C-0046</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0046/">Insecure capabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0046" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0048" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0048/">C-0048</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0048/">HostPath mount</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0048" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0049" data-sev="low" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0049/">C-0049</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0049/">Network mapping</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0049" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0050" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0050/">C-0050</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0050/">Resources CPU limit and request</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0050" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0052" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0052/">C-0052</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0052/">Instance Metadata API</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0052" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0053" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0053/">C-0053</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0053/">Access container service account</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0053" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0054" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0054/">C-0054</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0054/">Cluster internal networking</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0054" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0055" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0055/">C-0055</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0055/">Linux hardening</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0055" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0056" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0056/">C-0056</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0056/">Configured liveness probe</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0056" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0057" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0057/">C-0057</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0057/">Privileged container</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0057" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0058" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0058/">C-0058</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0058/">CVE-2021-25741 - Using symlink for arbitrary host file system access.</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0058" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0059" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0059/">C-0059</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0059/">CVE-2021-25742-nginx-ingress-snippet-annotation-vulnerability</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0059" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0061" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0061/">C-0061</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0061/">Pods in default namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0061" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0062" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0062/">C-0062</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0062/">Sudo in container entrypoint</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0062" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0063" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0063/">C-0063</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0063/">Portforwarding privileges</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0063" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0065" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0065/">C-0065</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0065/">No impersonation</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0065" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0066" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0066/">C-0066</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0066/">Secret/etcd encryption enabled</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0066" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0067" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0067/">C-0067</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0067/">Audit logs enabled</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0067" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0068" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0068/">C-0068</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0068/">PSP enabled</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0068" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0069" data-sev="critical" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0069/">C-0069</a>
      <span class="ks-badge ks-badge-critical">Critical</span>
    </div>
    <a class="ks-card-title" href="c-0069/">Disable anonymous access to Kubelet service</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0069" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0070" data-sev="critical" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0070/">C-0070</a>
      <span class="ks-badge ks-badge-critical">Critical</span>
    </div>
    <a class="ks-card-title" href="c-0070/">Enforce Kubelet client TLS authentication</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0070" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0073" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0073/">C-0073</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0073/">Naked pods</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0073" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0074" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0074/">C-0074</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0074/">Container runtime socket mounted</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0074" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0075" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0075/">C-0075</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0075/">Image pull policy on latest tag</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0075" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0076" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0076/">C-0076</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0076/">Label usage for resources</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0076" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0077" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0077/">C-0077</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0077/">K8s common labels usage</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0077" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0078" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0078/">C-0078</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0078/">Images from allowed registry</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0078" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0079" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0079/">C-0079</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0079/">CVE-2022-0185-linux-kernel-container-escape</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0079" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0081" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0081/">C-0081</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0081/">CVE-2022-24348-argocddirtraversal</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0081" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0083" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0083/">C-0083</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0083/">Workloads with Critical vulnerabilities exposed to external traffic</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0083" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0084" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0084/">C-0084</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0084/">Workloads with RCE vulnerabilities exposed to external traffic</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0084" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0085" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0085/">C-0085</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0085/">Workloads with excessive amount of vulnerabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0085" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0087" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0087/">C-0087</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0087/">CVE-2022-23648-containerd-fs-escape</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0087" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0088" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0088/">C-0088</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0088/">RBAC enabled</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0088" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0089" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0089/">C-0089</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0089/">CVE-2022-3172-aggregated-API-server-redirect</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0089" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0090" data-sev="critical" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0090/">C-0090</a>
      <span class="ks-badge ks-badge-critical">Critical</span>
    </div>
    <a class="ks-card-title" href="c-0090/">CVE-2022-39328-grafana-auth-bypass</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0090" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0091" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0091/">C-0091</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0091/">CVE-2022-47633-kyverno-signature-bypass</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0091" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0092" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0092/">C-0092</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0092/">Ensure that the API server pod specification file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0092" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0093" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0093/">C-0093</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0093/">Ensure that the API server pod specification file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0093" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0094" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0094/">C-0094</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0094/">Ensure that the controller manager pod specification file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0094" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0095" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0095/">C-0095</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0095/">Ensure that the controller manager pod specification file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0095" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0096" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0096/">C-0096</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0096/">Ensure that the scheduler pod specification file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0096" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0097" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0097/">C-0097</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0097/">Ensure that the scheduler pod specification file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0097" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0098" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0098/">C-0098</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0098/">Ensure that the etcd pod specification file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0098" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0099" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0099/">C-0099</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0099/">Ensure that the etcd pod specification file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0099" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0100" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0100/">C-0100</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0100/">Ensure that the Container Network Interface file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0100" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0101" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0101/">C-0101</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0101/">Ensure that the Container Network Interface file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0101" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0102" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0102/">C-0102</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0102/">Ensure that the etcd data directory permissions are set to 700 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0102" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0103" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0103/">C-0103</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0103/">Ensure that the etcd data directory ownership is set to etcd:etcd</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0103" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0104" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0104/">C-0104</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0104/">Ensure that the admin.conf file permissions are set to 600</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0104" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0105" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0105/">C-0105</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0105/">Ensure that the admin.conf file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0105" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0106" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0106/">C-0106</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0106/">Ensure that the scheduler.conf file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0106" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0107" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0107/">C-0107</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0107/">Ensure that the scheduler.conf file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0107" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0108" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0108/">C-0108</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0108/">Ensure that the controller-manager.conf file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0108" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0109" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0109/">C-0109</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0109/">Ensure that the controller-manager.conf file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0109" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0110" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0110/">C-0110</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0110/">Ensure that the Kubernetes PKI directory and file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0110" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0111" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0111/">C-0111</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0111/">Ensure that the Kubernetes PKI certificate file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0111" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0112" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0112/">C-0112</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0112/">Ensure that the Kubernetes PKI key file permissions are set to 600</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0112" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0113" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0113/">C-0113</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0113/">Ensure that the API Server --anonymous-auth argument is set to false</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0113" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0114" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0114/">C-0114</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0114/">Ensure that the API Server --token-auth-file parameter is not set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0114" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0115" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0115/">C-0115</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0115/">Ensure that the API Server --DenyServiceExternalIPs is not set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0115" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0116" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0116/">C-0116</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0116/">Ensure that the API Server --kubelet-client-certificate and --kubelet-client-key arguments are set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0116" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0117" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0117/">C-0117</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0117/">Ensure that the API Server --kubelet-certificate-authority argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0117" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0118" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0118/">C-0118</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0118/">Ensure that the API Server --authorization-mode argument is not set to AlwaysAllow</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0118" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0119" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0119/">C-0119</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0119/">Ensure that the API Server --authorization-mode argument includes Node</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0119" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0120" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0120/">C-0120</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0120/">Ensure that the API Server --authorization-mode argument includes RBAC</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0120" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0121" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0121/">C-0121</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0121/">Ensure that the admission control plugin EventRateLimit is set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0121" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0122" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0122/">C-0122</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0122/">Ensure that the admission control plugin AlwaysAdmit is not set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0122" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0123" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0123/">C-0123</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0123/">Ensure that the admission control plugin AlwaysPullImages is set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0123" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0124" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0124/">C-0124</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0124/">Ensure that the admission control plugin SecurityContextDeny is set if PodSecurityPolicy is not used</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0124" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0125" data-sev="low" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0125/">C-0125</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0125/">Ensure that the admission control plugin ServiceAccount is set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0125" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0126" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0126/">C-0126</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0126/">Ensure that the admission control plugin NamespaceLifecycle is set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0126" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0127" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0127/">C-0127</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0127/">Ensure that the admission control plugin NodeRestriction is set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0127" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0128" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0128/">C-0128</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0128/">Ensure that the API Server --secure-port argument is not set to 0</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0128" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0129" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0129/">C-0129</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0129/">Ensure that the API Server --profiling argument is set to false</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0129" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0130" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0130/">C-0130</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0130/">Ensure that the API Server --audit-log-path argument is set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0130" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0131" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0131/">C-0131</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0131/">Ensure that the API Server --audit-log-maxage argument is set to 30 or as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0131" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0132" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0132/">C-0132</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0132/">Ensure that the API Server --audit-log-maxbackup argument is set to 10 or as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0132" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0133" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0133/">C-0133</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0133/">Ensure that the API Server --audit-log-maxsize argument is set to 100 or as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0133" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0134" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0134/">C-0134</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0134/">Ensure that the API Server --request-timeout argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0134" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0135" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0135/">C-0135</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0135/">Ensure that the API Server --service-account-lookup argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0135" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0136" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0136/">C-0136</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0136/">Ensure that the API Server --service-account-key-file argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0136" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0137" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0137/">C-0137</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0137/">Ensure that the API Server --etcd-certfile and --etcd-keyfile arguments are set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0137" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0138" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0138/">C-0138</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0138/">Ensure that the API Server --tls-cert-file and --tls-private-key-file arguments are set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0138" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0139" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0139/">C-0139</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0139/">Ensure that the API Server --client-ca-file argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0139" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0140" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0140/">C-0140</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0140/">Ensure that the API Server --etcd-cafile argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0140" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0141" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0141/">C-0141</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0141/">Ensure that the API Server --encryption-provider-config argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0141" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0142" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0142/">C-0142</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0142/">Ensure that encryption providers are appropriately configured</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0142" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0143" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0143/">C-0143</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0143/">Ensure that the API Server only makes use of Strong Cryptographic Ciphers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0143" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0144" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0144/">C-0144</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0144/">Ensure that the Controller Manager --terminated-pod-gc-threshold argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0144" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0145" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0145/">C-0145</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0145/">Ensure that the Controller Manager --profiling argument is set to false</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0145" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0146" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0146/">C-0146</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0146/">Ensure that the Controller Manager --use-service-account-credentials argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0146" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0147" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0147/">C-0147</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0147/">Ensure that the Controller Manager --service-account-private-key-file argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0147" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0148" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0148/">C-0148</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0148/">Ensure that the Controller Manager --root-ca-file argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0148" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0149" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0149/">C-0149</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0149/">Ensure that the Controller Manager RotateKubeletServerCertificate argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0149" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0150" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0150/">C-0150</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0150/">Ensure that the Controller Manager --bind-address argument is set to 127.0.0.1</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0150" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0151" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0151/">C-0151</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0151/">Ensure that the Scheduler --profiling argument is set to false</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0151" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0152" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0152/">C-0152</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0152/">Ensure that the Scheduler --bind-address argument is set to 127.0.0.1</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0152" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0153" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0153/">C-0153</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0153/">Ensure that the --cert-file and --key-file arguments are set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0153" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0154" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0154/">C-0154</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0154/">Ensure that the --client-cert-auth argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0154" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0155" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0155/">C-0155</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0155/">Ensure that the --auto-tls argument is not set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0155" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0156" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0156/">C-0156</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0156/">Ensure that the --peer-cert-file and --peer-key-file arguments are set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0156" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0157" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0157/">C-0157</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0157/">Ensure that the --peer-client-cert-auth argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0157" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0158" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0158/">C-0158</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0158/">Ensure that the --peer-auto-tls argument is not set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0158" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0159" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0159/">C-0159</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0159/">Ensure that a unique Certificate Authority is used for etcd</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0159" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0160" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0160/">C-0160</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0160/">Ensure that a minimal audit policy is created</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0160" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0161" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0161/">C-0161</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0161/">Ensure that the audit policy covers key security concerns</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0161" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0162" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0162/">C-0162</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0162/">Ensure that the kubelet service file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0162" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0163" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0163/">C-0163</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0163/">Ensure that the kubelet service file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0163" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0164" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0164/">C-0164</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0164/">If proxy kubeconfig file exists ensure permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0164" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0165" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0165/">C-0165</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0165/">If proxy kubeconfig file exists ensure ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0165" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0166" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0166/">C-0166</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0166/">Ensure that the --kubeconfig kubelet.conf file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0166" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0167" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0167/">C-0167</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0167/">Ensure that the --kubeconfig kubelet.conf file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0167" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0168" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0168/">C-0168</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0168/">Ensure that the certificate authorities file permissions are set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0168" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0169" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0169/">C-0169</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0169/">Ensure that the client certificate authorities file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0169" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0170" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0170/">C-0170</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0170/">If the kubelet config.yaml configuration file is being used validate permissions set to 600 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0170" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0171" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0171/">C-0171</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0171/">If the kubelet config.yaml configuration file is being used validate file ownership is set to root:root</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0171" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0172" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0172/">C-0172</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0172/">Ensure that the --anonymous-auth argument is set to false</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0172" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0173" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0173/">C-0173</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0173/">Ensure that the --authorization-mode argument is not set to AlwaysAllow</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0173" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0174" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0174/">C-0174</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0174/">Ensure that the --client-ca-file argument is set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0174" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0175" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0175/">C-0175</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0175/">Verify that the --read-only-port argument is set to 0</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0175" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0176" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0176/">C-0176</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0176/">Ensure that the --streaming-connection-idle-timeout argument is not set to 0</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0176" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0177" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0177/">C-0177</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0177/">Ensure that the --protect-kernel-defaults argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0177" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0178" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0178/">C-0178</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0178/">Ensure that the --make-iptables-util-chains argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0178" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0179" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0179/">C-0179</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0179/">Ensure that the --hostname-override argument is not set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0179" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0180" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0180/">C-0180</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0180/">Ensure that the --event-qps argument is set to 0 or a level which ensures appropriate event capture</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0180" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0181" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0181/">C-0181</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0181/">Ensure that the --tls-cert-file and --tls-private-key-file arguments are set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0181" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0182" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0182/">C-0182</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0182/">Ensure that the --rotate-certificates argument is not set to false</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0182" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0183" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0183/">C-0183</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0183/">Verify that the RotateKubeletServerCertificate argument is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0183" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0184" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0184/">C-0184</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0184/">Ensure that the Kubelet only makes use of Strong Cryptographic Ciphers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0184" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0185" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0185/">C-0185</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0185/">Ensure that the cluster-admin role is only used where required</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0185" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0186" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0186/">C-0186</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0186/">Minimize access to secrets</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0186" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0187" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0187/">C-0187</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0187/">Minimize wildcard use in Roles and ClusterRoles</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0187" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0188" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0188/">C-0188</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0188/">Minimize access to create pods</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0188" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0189" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0189/">C-0189</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0189/">Ensure that default service accounts are not actively used</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0189" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0190" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0190/">C-0190</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0190/">Ensure that Service Account Tokens are only mounted where necessary</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0190" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0191" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0191/">C-0191</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0191/">Limit use of the Bind, Impersonate and Escalate permissions in the Kubernetes cluster</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0191" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0192" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0192/">C-0192</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0192/">Ensure that the cluster has at least one active policy control mechanism in place</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0192" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0193" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0193/">C-0193</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0193/">Minimize the admission of privileged containers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0193" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0194" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0194/">C-0194</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0194/">Minimize the admission of containers wishing to share the host process ID namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0194" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0195" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0195/">C-0195</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0195/">Minimize the admission of containers wishing to share the host IPC namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0195" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0196" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0196/">C-0196</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0196/">Minimize the admission of containers wishing to share the host network namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0196" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0197" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0197/">C-0197</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0197/">Minimize the admission of containers with allowPrivilegeEscalation</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0197" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0198" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0198/">C-0198</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0198/">Minimize the admission of root containers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0198" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0199" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0199/">C-0199</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0199/">Minimize the admission of containers with the NET_RAW capability</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0199" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0200" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0200/">C-0200</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0200/">Minimize the admission of containers with added capabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0200" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0201" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0201/">C-0201</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0201/">Minimize the admission of containers with capabilities assigned</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0201" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0202" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0202/">C-0202</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0202/">Minimize the admission of Windows HostProcess Containers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0202" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0203" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0203/">C-0203</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0203/">Minimize the admission of HostPath volumes</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0203" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0204" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0204/">C-0204</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0204/">Minimize the admission of containers which use HostPorts</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0204" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0205" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0205/">C-0205</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0205/">Ensure that the CNI in use supports Network Policies</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0205" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0206" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0206/">C-0206</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0206/">Ensure that all Namespaces have Network Policies defined</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0206" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0207" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0207/">C-0207</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0207/">Prefer using secrets as files over secrets as environment variables</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0207" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0208" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0208/">C-0208</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0208/">Consider external secret storage</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0208" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0209" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0209/">C-0209</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0209/">Create administrative boundaries between resources using namespaces</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0209" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0210" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0210/">C-0210</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0210/">Ensure that the seccomp profile is set to docker/default in your pod definitions</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0210" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0211" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0211/">C-0211</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0211/">Apply Security Context to Your Pods and Containers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0211" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0212" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0212/">C-0212</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0212/">The default namespace should not be used</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0212" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0213" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0213/">C-0213</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0213/">Minimize the admission of privileged containers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0213" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0214" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0214/">C-0214</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0214/">Minimize the admission of containers wishing to share the host process ID namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0214" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0215" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0215/">C-0215</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0215/">Minimize the admission of containers wishing to share the host IPC namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0215" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0216" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0216/">C-0216</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0216/">Minimize the admission of containers wishing to share the host network namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0216" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0217" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0217/">C-0217</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0217/">Minimize the admission of containers with allowPrivilegeEscalation</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0217" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0218" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0218/">C-0218</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0218/">Minimize the admission of root containers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0218" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0219" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0219/">C-0219</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0219/">Minimize the admission of containers with added capabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0219" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0220" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0220/">C-0220</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0220/">Minimize the admission of containers with capabilities assigned</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0220" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0221" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0221/">C-0221</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0221/">Ensure Image Vulnerability Scanning using Amazon ECR image scanning or a third party provider</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0221" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0222" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0222/">C-0222</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0222/">Minimize user access to Amazon ECR</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0222" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0223" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0223/">C-0223</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0223/">Minimize cluster access to read-only for Amazon ECR</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0223" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0225" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0225/">C-0225</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0225/">Prefer using dedicated EKS Service Accounts</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0225" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0226" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0226/">C-0226</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0226/">Prefer using a container-optimized OS when possible</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0226" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0227" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0227/">C-0227</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0227/">Restrict Access to the Control Plane Endpoint</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0227" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0228" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0228/">C-0228</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0228/">Ensure clusters are created with Private Endpoint Enabled and Public Access Disabled</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0228" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0229" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0229/">C-0229</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0229/">Ensure clusters are created with Private Nodes</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0229" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0230" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0230/">C-0230</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0230/">Ensure Network Policy is Enabled and set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0230" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0231" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0231/">C-0231</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0231/">Encrypt traffic to HTTPS load balancers with TLS certificates</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0231" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0232" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0232/">C-0232</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0232/">Manage Kubernetes RBAC users with AWS IAM Authenticator for Kubernetes or Upgrade to AWS CLI v1.16.156</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0232" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0233" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0233/">C-0233</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0233/">Consider Fargate for running untrusted workloads</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0233" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0234" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0234/">C-0234</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0234/">Consider external secret storage</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0234" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0235" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0235/">C-0235</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0235/">Ensure that the kubelet configuration file has permissions set to 644 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0235" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0236" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0236/">C-0236</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0236/">Verify image signature</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0236" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0237" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0237/">C-0237</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0237/">Check if signature exists</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0237" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0238" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0238/">C-0238</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0238/">Ensure that the kubeconfig file permissions are set to 644 or more restrictive</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0238" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0239" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0239/">C-0239</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0239/">Prefer using dedicated AKS Service Accounts</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0239" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0240" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0240/">C-0240</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0240/">Ensure Network Policy is Enabled and set as appropriate</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0240" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0241" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0241/">C-0241</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0241/">Use Azure RBAC for Kubernetes Authorization.</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0241" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0242" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0242/">C-0242</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0242/">Hostile multi-tenant workloads</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0242" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0243" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0243/">C-0243</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0243/">Ensure Image Vulnerability Scanning using Azure Defender image scanning or a third party provider</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0243" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0244" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0244/">C-0244</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0244/">Ensure Kubernetes Secrets are encrypted</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0244" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0245" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0245/">C-0245</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0245/">Encrypt traffic to HTTPS load balancers with TLS certificates</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0245" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0246" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0246/">C-0246</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0246/">Avoid use of system:masters group</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0246" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0247" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0247/">C-0247</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0247/">Restrict Access to the Control Plane Endpoint</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0247" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0248" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0248/">C-0248</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0248/">Ensure clusters are created with Private Nodes</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0248" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0249" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0249/">C-0249</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0249/">Restrict untrusted workloads</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0249" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0250" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0250/">C-0250</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0250/">Minimize cluster access to read-only for Azure Container Registry (ACR)</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0250" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0251" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0251/">C-0251</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0251/">Minimize user access to Azure Container Registry (ACR)</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0251" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0252" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0252/">C-0252</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0252/">Ensure clusters are created with Private Endpoint Enabled and Public Access Disabled</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0252" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0253" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0253/">C-0253</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0253/">Deprecated Kubernetes image registry</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0253" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0254" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0254/">C-0254</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0254/">Enable audit Logs</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0254" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0255" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0255/">C-0255</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0255/">Workload with secret access</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0255" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0256" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0256/">C-0256</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0256/">External facing</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0256" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0257" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0257/">C-0257</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0257/">Workload with PVC access</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0257" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0258" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0258/">C-0258</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0258/">Workload with ConfigMap access</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0258" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0259" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0259/">C-0259</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0259/">Workload with credential access</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0259" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0260" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0260/">C-0260</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0260/">Missing network policy</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0260" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0261" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0261/">C-0261</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0261/">ServiceAccount token mounted</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0261" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0262" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0262/">C-0262</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0262/">Anonymous user has RoleBinding</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0262" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0263" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0263/">C-0263</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0263/">Ingress uses TLS</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0263" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0264" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0264/">C-0264</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0264/">PersistentVolume without encyption</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0264" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0265" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0265/">C-0265</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0265/">system:authenticated user has elevated roles</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0265" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0266" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0266/">C-0266</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0266/">Exposure to internet via Gateway API or Istio Ingress</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0266" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0267" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0267/">C-0267</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0267/">Workload with cluster takeover roles</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0267" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0268" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0268/">C-0268</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0268/">Ensure CPU requests are set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0268" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0269" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0269/">C-0269</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0269/">Ensure memory requests are set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0269" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0270" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0270/">C-0270</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0270/">Ensure CPU limits are set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0270" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0271" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0271/">C-0271</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0271/">Ensure memory limits are set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0271" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0272" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0272/">C-0272</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0272/">Workload with administrative roles</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0272" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0273" data-sev="low" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0273/">C-0273</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0273/">Outdated Kubernetes version</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0273" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0274" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0274/">C-0274</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0274/">Verify Authenticated Service</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0274" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0275" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0275/">C-0275</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0275/">Minimize the admission of containers wishing to share the host process ID namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0275" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0276" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0276/">C-0276</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0276/">Minimize the admission of containers wishing to share the host IPC namespace</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0276" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0277" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0277/">C-0277</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0277/">Ensure that the API Server only makes use of Strong Cryptographic Ciphers</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0277" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0278" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0278/">C-0278</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0278/">Minimize access to create persistent volumes</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0278" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0279" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0279/">C-0279</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0279/">Minimize access to the proxy sub-resource of nodes</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0279" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0280" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0280/">C-0280</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0280/">Minimize access to the approval sub-resource of certificatesigningrequests objects</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0280" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0281" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0281/">C-0281</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0281/">Minimize access to webhook configuration objects</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0281" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0282" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0282/">C-0282</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0282/">Minimize access to the service account token creation</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0282" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0283" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0283/">C-0283</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0283/">Ensure that the API Server --DenyServiceExternalIPs is set</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0283" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0284" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0284/">C-0284</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0284/">Ensure that the Kubelet is configured to limit pod PIDS</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0284" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0285" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0285/">C-0285</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0285/">Cluster Access Manager API to streamline and enhance the management of access controls within EKS clusters</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0285" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0286" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0286/">C-0286</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0286/">Client certificate authentication should not be used for users</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0286" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0287" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0287/">C-0287</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0287/">Service account token authentication should not be used for users</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0287" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0288" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0288/">C-0288</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0288/">Bootstrap token authentication should not be used for users</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0288" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0289" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0289/">C-0289</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0289/">Configure Image Provenance using ImagePolicyWebhook admission controller</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0289" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0290" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0290/">C-0290</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0290/">Ensure that the --service-account-extend-token-expiration parameter is set to false</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0290" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0291" data-sev="medium" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0291/">C-0291</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0291/">Ensure that the kube-proxy metrics service is bound to localhost</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0291" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0292" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0292/">C-0292</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0292/">Nginx Ingress Controller End of Life</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0292" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0293" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0293/">C-0293</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0293/">Service with no workload</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0293" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0294" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0294/">C-0294</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0294/">Deprecated serviceAccount field</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0294" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0295" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0295/">C-0295</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0295/">Duplicate environment variable</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0295" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0296" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0296/">C-0296</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0296/">Mismatching selector</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0296" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0297" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0297/">C-0297</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0297/">Agent Sandbox hardened runtime class</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0297" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0298" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0298/">C-0298</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0298/">Dangling Ingress backend</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0298" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0299" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0299/">C-0299</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0299/">Dangling NetworkPolicy</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0299" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0300" data-sev="medium" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0300/">C-0300</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0300/">Dangling HPA target</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0300" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0301" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0301/">C-0301</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0301/">Agent Sandbox egress policy enforcement</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0301" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0302" data-sev="medium" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0302/">C-0302</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0302/">Dangling Gateway API backend</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0302" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0303" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0303/">C-0303</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0303/">Agent Sandbox resource ceilings</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0303" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0304" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0304/">C-0304</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0304/">Agent Sandbox image provenance</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0304" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0305" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0305/">C-0305</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0305/">No rolling update strategy</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0305" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0306" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0306/">C-0306</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0306/">Images not pinned to digest</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0306" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0307" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0307/">C-0307</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0307/">Non-existent service account</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0307" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0308" data-sev="medium" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0308/">C-0308</a>
      <span class="ks-badge ks-badge-medium">Medium</span>
    </div>
    <a class="ks-card-title" href="c-0308/">Minimize user access to GCP Artifact Registry</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0308" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0309" data-sev="high" data-cat="rbac">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0309/">C-0309</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0309/">Agent Sandbox service account token isolation</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0309" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0311" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0311/">C-0311</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0311/">Agent Sandbox container resource limits</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0311" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0312" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0312/">C-0312</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0312/">Agent runtime image digest pinning</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0312" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0313" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0313/">C-0313</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0313/">Agent runtime image registries</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0313" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0314" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0314/">C-0314</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0314/">Agent Sandbox managed network policy</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0314" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0315" data-sev="high" data-cat="network">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0315/">C-0315</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0315/">Agent Sandbox strict egress policy</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0315" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0316" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0316/">C-0316</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0316/">Agent Sandbox claim override restrictions</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0316" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0317" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0317/">C-0317</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0317/">Agent Substrate Worker Pod resource ceilings</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0317" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0318" data-sev="low" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0318/">C-0318</a>
      <span class="ks-badge ks-badge-low">Low</span>
    </div>
    <a class="ks-card-title" href="c-0318/">Ensure that the --seccomp-default parameter is set to true</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0318" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0319" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0319/">C-0319</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0319/">Mount security options</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0319" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0320" data-sev="high" data-cat="cluster">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0320/">C-0320</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0320/">Kubernetes API server has known vulnerabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0320" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0321" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0321/">C-0321</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0321/">Kubelet has known vulnerabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0321" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0322" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0322/">C-0322</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0322/">Container runtime has known vulnerabilities</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0322" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>
  <div class="ks-control-card" data-id="C-0327" data-sev="high" data-cat="container">
    <div class="ks-card-header">
      <a class="ks-card-id" href="c-0327/">C-0327</a>
      <span class="ks-badge ks-badge-high">High</span>
    </div>
    <a class="ks-card-title" href="c-0327/">Kagent MCP server unauthenticated</a>
    <div class="ks-card-footer">
      <button type="button" class="ks-copy-cmd-btn" data-cmd="kubescape scan control C-0327" title="Copy scan command">📋 Copy scan command</button>
    </div>
  </div>

<!-- ks:controls:cards:end -->
</div>

<div id="ks-no-results" class="ks-no-results" style="display:none;">
  <p>No controls found matching your criteria.</p>
  <button type="button" id="ks-reset-filters" class="ks-reset-btn">Reset filters</button>
</div>