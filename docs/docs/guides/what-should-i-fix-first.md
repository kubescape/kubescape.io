# What should I fix first?

This guide goes from an empty [kind](https://kind.sigs.k8s.io/) cluster to asking an AI assistant "What should I fix first?" with Kubescape's MCP server, and explains how to read the answer. The assistant calls the `what_to_fix_first` tool, which ranks the workloads Kubescape has already scanned by what makes their vulnerabilities urgent: severity, whether the vulnerable package is loaded at runtime, exposure, blast radius and whether a fix exists.

The full scoring reference is in the [MCP server documentation](https://github.com/kubescape/kubescape/blob/master/docs/mcp-server.md#what_to_fix_first) in the Kubescape repository.

You need `kind`, `kubectl`, `helm` and the Kubescape CLI. `what_to_fix_first` is not in the latest release (v4.0.21) yet, so build the CLI from the `master` branch and use that binary for the rest of the guide:

```sh
git clone https://github.com/kubescape/kubescape.git
cd kubescape
go build -o kubescape .
```

To confirm the binary has the tool, list the server's tools; no cluster is needed for this:

```sh
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"check","version":"1"}}}' '{"jsonrpc":"2.0","method":"notifications/initialized"}' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | ./kubescape mcpserver --workspace . | grep -o '"name":"what_to_fix_first"'
```

It prints `"name":"what_to_fix_first"` when the tool is present. The other methods in the [installation guide](../install-cli.md) install the latest release, which does not have this tool yet.

## 1. Create a kind cluster

```sh
kind create cluster --name kubescape-demo
kubectl config use-context kind-kubescape-demo
```

## 2. Install the operator with vulnerability scanning and relevancy

```sh
helm repo add kubescape https://kubescape.github.io/helm-charts/
helm repo update
helm upgrade --install kubescape kubescape/kubescape-operator -n kubescape --create-namespace \
  --set clusterName=kind-kubescape-demo \
  --set capabilities.vulnerabilityScan=enable \
  --set capabilities.relevancy=enable
kubectl get pods -n kubescape
```

Both capabilities matter for this guide. `vulnerabilityScan` stores the vulnerability reports the tool reads. `relevancy` turns on runtime profiling and adds a second, filtered report per workload container with only the packages that were actually loaded; without it the tool cannot tell whether a package is loaded and says `unknown` for every finding. Both are already `enable` in the kubescape-operator chart's default values, so the two `--set` flags only make the requirement explicit and guard against a non-default install; if you installed the operator earlier with its defaults, you do not need to reinstall it. See [Why is a signal unknown?](#why-is-a-signal-unknown).

The operator is ready when its pods are `Running`. The image scans start with the next scheduled pass; [Monitoring vulnerabilities across your cluster](vulnerability-monitoring.md#2-wait-for-the-first-results) explains how to trigger one immediately.

## 3. Wait for the first scans

```sh
kubectl get vulnerabilitymanifestsummaries -A
```

The list fills in as workload images are catalogued and scanned. Every distinct image is pulled once, so a fresh cluster takes a few minutes rather than seconds. You can ask the assistant before every workload is listed; the answer covers what has been stored so far.

## 4. Start the Kubescape MCP server

The server reads the cluster through your kubeconfig and speaks MCP over standard input and output, so the MCP client starts it for you. Start it by hand only to check it runs:

```sh
./kubescape mcpserver
```

It waits for MCP traffic and exits when the terminal closes. For a network client, `./kubescape mcpserver --transport sse --port 8080` serves the same tools over Server-Sent Events instead.

## 5. Connect one MCP client

Register the server in your client and restart it. For Cursor, the configuration lives in `.cursor/mcp.json`; Claude Desktop uses the same shape in `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "kubescape": {
      "command": "/absolute/path/to/kubescape",
      "args": ["mcpserver"]
    }
  }
}
```

Use the absolute path to the binary you built, because the client does not inherit your shell's `PATH`. The [MCP server page](../mcp-server.md) lists the available tools and the rest of the setup.

## 6. Ask the question

In a new chat, ask:

> What should I fix first, and why?

The assistant calls `what_to_fix_first` and gets a ranking, highest score first. The response is JSON with the pieces you need to judge it:

- `score` — a workload's most urgent finding's score;
- `exposure` (`external`, `open`, `unknown` or `isolated`) with `via`, the Service, Ingress or route that reaches it;
- `blast_radius` (`cluster`, `namespace`, `unknown` or `none`) with `via`, the ServiceAccount and the RBAC permissions that give it;
- `findings` — how many findings the workload has, how many are critical or high, loaded, and loaded and fixable;
- `top_findings` — the findings behind the score, each with `loaded` (`yes`, `no` or `unknown`), `fixable` and `fixed_in`.

A shortened example answer, taken from the tool reference in the Kubescape repository (your scores and findings will differ):

```json
{
  "scope": {"namespace": "all namespaces", "min_severity": "High"},
  "total": 23, "returned": 1, "truncated": true,
  "narrow_with": {"namespace": {"bench": 21, "demo": 2}},
  "items": [
    {
      "rank": 1,
      "score": 130,
      "workload": {"namespace": "bench", "kind": "Deployment", "name": "grafana"},
      "exposure": {"value": "external", "via": ["NodePort bench/grafana"]},
      "blast_radius": {"value": "cluster", "via": ["ServiceAccount bench/sa-admin"], "reason": "can act as cluster-admin"},
      "findings": {"total": 271, "critical_high": 271, "loaded": 196, "loaded_fixable": 169},
      "top_findings": [
        {"id": "CVE-2023-24531", "package": "stdlib", "version": "go1.20.4", "severity": "Critical", "fixable": true, "fixed_in": "1.21.0-0", "loaded": "yes", "container": "grafana", "score": 130}
      ]
    }
  ],
  "signals_not_used": [{"signal": "exploited", "reason": "..."}]
}
```

Read it top to bottom:

1. The first workload is the one to fix first. Here it is externally reachable through a NodePort, its ServiceAccount can act as cluster-admin, and the package with the critical vulnerability is loaded.
2. In `top_findings`, prefer findings with `"loaded": "yes"` and `"fixable": true`, and upgrade to `fixed_in`.
3. `loaded_fixable` in `findings` is how many of the workload's findings you can clear with an upgrade right away.
4. If `truncated` is `true`, `narrow_with` shows how many workloads each namespace has. Ask about one namespace instead of raising `limit`. The tool takes `namespace`, `min_severity`, `limit` and `top_findings`, and three filters: `exposure` (any of `external`, `open`, `unknown` or `isolated`), `loaded_only` (drops findings whose package is known not to be loaded; `unknown` is kept because it is not proof the package is unused) and `fixable_only` (keeps findings with a fixed version). Exposure and blast radius are always computed for every ranked workload; the filters narrow what is counted and ranked.

## Why is a signal unknown?

A signal Kubescape could not determine is reported as `unknown` with a `reason`, never as `safe`. The common causes:

- **Loaded is `unknown` because relevancy is off.** If the operator's `capabilities.relevancy` is not `enable`, the workload's report is not filtered and Kubescape does not know which packages are loaded. Turn it on with `--set capabilities.relevancy=enable`.
- **Loaded is `unknown` because profiling is not finished.** Runtime profiling is a learning window; until it completes for a container, a package that was not seen loaded yet may still be loaded. Wait for the window to end and ask again.
- **Only the loaded vulnerabilities are ranked.** If the full image report is missing for a container, the answer carries a warning saying so and covers only the vulnerabilities in that container's filtered report.
- **Exposure is `unknown` because your credentials cannot read Services, Ingresses or Gateway API routes**, for example when `kubectl` is limited to one namespace. Use credentials that can list them cluster-wide. The same happens when a Gateway API route in another namespace points at the workload's Service and the ReferenceGrant that would allow it cannot be checked.
- **Blast radius is `unknown` because the RBAC analysis could not resolve the workload**, for example when the pod template could not be read. The answer carries a warning naming the workload.

Known-exploited (KEV) and EPSS data are not stored in the cluster yet, so no finding gets points for being exploited; the answer lists `exploited` under `signals_not_used`.
