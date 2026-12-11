# In-cluster MCP endpoint

The Kubescape operator can serve a read-only [MCP](https://modelcontextprotocol.io) (Model Context Protocol) endpoint. An AI agent that runs in the cluster, or any MCP client with a Kubernetes token, can then read Kubescape's results: vulnerabilities, configuration scans, SBOMs and container profiles.

This page explains how to turn the endpoint on, give an agent access, and connect a client. The full list of tools, arguments and limits is in the [storage reference](https://github.com/kubescape/storage/blob/main/docs/features/mcp-endpoint.md).

## How it differs from the CLI's MCP server

Kubescape has two MCP servers. Pick the one that matches where your agent runs.

| | [CLI MCP server](mcp-server.md) | In-cluster MCP endpoint (this page) |
|---|---|---|
| Runs | on your machine, as `kubescape mcpserver` | inside the cluster, in Kubescape's storage component |
| Identity | your kubeconfig | the agent's own ServiceAccount (or any Kubernetes token) |
| Access check | what your kubeconfig allows | kube-apiserver checks RBAC for the call, and storage checks RBAC again for every object a tool reads |
| Tools | reading stored results, plus live scans and remediation | reading stored results only |
| Typical client | an IDE such as Cursor or Claude Desktop | an agent running in the cluster, such as one built with Kagent |

## How it works

The agent calls kube-apiserver, not storage directly. kube-apiserver authenticates the caller, checks that it may use the endpoint, and forwards the call to storage. Storage runs the tool and checks every read against the caller's own permissions, so an agent only sees what its ServiceAccount is allowed to see.

```mermaid
flowchart LR
    Agent["AI agent<br/>(ServiceAccount token)"] -->|"MCP over HTTPS"| API["kube-apiserver<br/>authentication + RBAC"]
    API -->|"forwards the call"| Storage["Kubescape storage<br/>MCP endpoint"]
    Storage -->|"RBAC check for every read"| API
    Storage --> Data["Stored results<br/>vulnerabilities, scans,<br/>SBOMs, profiles"]
```

The endpoint is a subresource of the Kubescape API, at this path:

```
/apis/spdx.softwarecomposition.kubescape.io/v1beta1/namespaces/<namespace>/mcpservers/default/mcp
```

The `<namespace>` in the path decides where the caller needs permission to use the endpoint. A tool's `namespace` argument defaults to it.

## Prerequisites

- The Kubescape operator Helm chart, version 1.42.0 or later. This is the first version with the `storage.mcp` settings.
- Kubescape storage v0.0.434 or later, for everything on this page. Chart 1.42.0 installs storage v0.0.382 by default, which serves only the five vulnerability and SBOM tools, without the counts and limits described below. Step 1 shows how to choose the newer image.
- `kubectl` access to the cluster with permission to create RoleBindings.
- For the examples: `curl` and `jq`.

## Step 1: Turn the endpoint on

The endpoint is off by default. Turn it on with the chart:

```bash
helm upgrade --install kubescape kubescape/kubescape-operator -n kubescape --reuse-values \
  --set storage.mcp.enabled=true \
  --set storage.image.tag=v0.0.434
```

Leave out `storage.image.tag` once the chart's default storage image is v0.0.434 or later.

This also creates two ClusterRoles to give to agents (`storage.mcp.readerClusterRoles`, on by default):

| ClusterRole | What it allows |
|---|---|
| `kubescape-mcp-reader` | Using the endpoint, and reading vulnerability reports and configuration scans |
| `kubescape-mcp-runtime-reader` | Reading SBOMs (full package lists) and container profiles (runtime behaviour). These are more sensitive, so they are granted separately. |

Chart 1.42.0 has two gaps in `kubescape-mcp-reader`, both fixed in later chart versions:

- It does not allow reading configuration scan summaries, so the `list_configuration_security_scan_summaries` tool answers `RBAC_DENIED`.
- It allows only `create` on the endpoint, not `get`. Clients built on the MCP TypeScript SDK, such as Gemini CLI, send a `GET` after connecting to open a stream for messages from the server, and chart 1.42.0 refuses it with HTTP 403. Depending on the client, it reports `Failed to open SSE stream: Forbidden` and carries on, or disconnects before it lists the tools. Step 2 shows how to allow the `GET` on chart 1.42.0.

## Step 2: Give an agent access

An agent needs a ServiceAccount and two kinds of permission:

1. Permission to use the endpoint in the namespace of the URL.
2. Permission to read Kubescape's results where they are stored. Vulnerability reports and SBOMs are stored in Kubescape's namespace (usually `kubescape`). Configuration scans and container profiles are stored in the namespace of each workload.

The commands below create a ServiceAccount `agent` in a namespace `ai-agent`, let it use the endpoint there, and let it read the results in `kubescape`:

```bash
kubectl create namespace ai-agent
kubectl -n ai-agent create serviceaccount agent

# use the endpoint in ai-agent
kubectl -n ai-agent create rolebinding agent-mcp \
  --clusterrole=kubescape-mcp-reader --serviceaccount=ai-agent:agent

# read vulnerability reports and cluster-wide scan results in kubescape
kubectl -n kubescape create rolebinding ai-agent-mcp \
  --clusterrole=kubescape-mcp-reader --serviceaccount=ai-agent:agent

# optional: also read SBOMs and container profiles in kubescape
# kubectl -n kubescape create rolebinding ai-agent-mcp-runtime \
#   --clusterrole=kubescape-mcp-runtime-reader --serviceaccount=ai-agent:agent
```

With chart 1.42.0, also allow the `GET` that TypeScript SDK clients send (later chart versions include it in `kubescape-mcp-reader`):

```bash
kubectl create clusterrole kubescape-mcp-stream \
  --verb=get --resource=mcpservers.spdx.softwarecomposition.kubescape.io/mcp
kubectl -n ai-agent create rolebinding agent-mcp-stream \
  --clusterrole=kubescape-mcp-stream --serviceaccount=ai-agent:agent
```

To let the agent read the configuration scans of the workloads in another namespace, add the same `kubescape-mcp-reader` RoleBinding in that namespace.

Check the access:

```bash
kubectl auth can-i create mcpservers.spdx.softwarecomposition.kubescape.io --subresource=mcp \
  -n ai-agent --as=system:serviceaccount:ai-agent:agent
kubectl auth can-i get mcpservers.spdx.softwarecomposition.kubescape.io --subresource=mcp \
  -n ai-agent --as=system:serviceaccount:ai-agent:agent
```

Both answers should be `yes`. With chart 1.42.0, the second one is `no` until you add the `kubescape-mcp-stream` role above.

## Step 3: Connect a client

The endpoint uses MCP's streamable HTTP transport. Any MCP client that supports it needs three settings:

- **URL:** the kube-apiserver address plus the endpoint path. Inside a pod this is `https://kubernetes.default.svc/apis/spdx.softwarecomposition.kubescape.io/v1beta1/namespaces/ai-agent/mcpservers/default/mcp`.
- **Header:** `Authorization: Bearer <token>`. Inside a pod, use the ServiceAccount token at `/var/run/secrets/kubernetes.io/serviceaccount/token`.
- **CA certificate:** the cluster's CA, so that the client trusts kube-apiserver. Inside a pod it is at `/var/run/secrets/kubernetes.io/serviceaccount/ca.crt`.

To try it from your machine with `curl`, get a short-lived token for the ServiceAccount and the cluster's CA from your kubeconfig:

```bash
TOKEN=$(kubectl -n ai-agent create token agent --duration=1h)
APISERVER=$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')
kubectl config view --raw --minify -o jsonpath='{.clusters[0].cluster.certificate-authority-data}' | base64 -d > ca.crt
URL="$APISERVER/apis/spdx.softwarecomposition.kubescape.io/v1beta1/namespaces/ai-agent/mcpservers/default/mcp"

mcp() {
  curl -sS --cacert ca.crt -H "Authorization: Bearer $TOKEN" \
    -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
    "$URL" -d "$1"
}
```

List the tools:

```bash
mcp '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | jq -r '.result.tools[].name'
```

Call one. A tool's answer is JSON text in `result.content[0].text`:

```bash
mcp '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"list_vulnerability_manifests","arguments":{"namespace":"kubescape","level":"workload","limit":2}}}' \
  | jq '.result.content[0].text | fromjson'
```

For a client configuration file, such as Gemini CLI's, see the [storage reference](https://github.com/kubescape/storage/blob/main/docs/features/mcp-endpoint.md#calling-it).

## Keeping answers small

AI agents keep everything they read in their context, so the tools are built to answer with little data:

- List tools return one page at a time. Pass the returned `continue` (or `next_offset` as `offset`) only when you need more.
- Filters such as `min_severity` and `fixable_only` cut the answer before it is sent. Some answers include `counts` and `narrow_with`, which say how many entries each filter would leave, so the agent can ask a narrower question instead of reading every page.
- A filter can leave a page empty while `continue` is still set: the filter is applied to each page of stored objects, so the next page can still have matches.
- An answer larger than `storage.mcp.maxResponseBytes` (256 KiB by default) fails with a message that says how to ask for less.

## Tuning

These chart values limit the load that MCP calls can put on storage. They are in chart versions after 1.42.0; with chart 1.42.0, storage uses the defaults shown.

| Value | Default | Meaning |
|---|---|---|
| `storage.mcp.callTimeout` | `20s` | Longest one tool call may run |
| `storage.mcp.maxResponseBytes` | `262144` | Largest tool answer, in bytes |
| `storage.mcp.maxRunning` | `1` | Tool calls that run at the same time |
| `storage.mcp.maxWaiting` | `10` | Tool calls that may wait for a free slot |
| `storage.mcp.maxWait` | `30s` | Longest a call waits before it is answered with HTTP 429 |

## Troubleshooting

| What you see | Cause | Fix |
|---|---|---|
| HTTP 403 from kube-apiserver: `cannot create resource "mcpservers/mcp" ... in the namespace "..."` | The caller may not use the endpoint in the namespace of the URL | Bind `kubescape-mcp-reader` in that namespace, or use a namespace where it is bound |
| A tool answer with `"code":"RBAC_DENIED"` | The caller may use the endpoint but may not read that kind of object in that namespace | Bind the ClusterRole that covers it (`kubescape-mcp-reader` or `kubescape-mcp-runtime-reader`) in the namespace the tool reads |
| HTTP 404 for the endpoint path | The endpoint is off | Set `storage.mcp.enabled=true` |
| HTTP 429 | Too many calls at once | Retry after the time in the `Retry-After` header, or raise `storage.mcp.maxRunning` |
| A client connects but lists no tools, or reports `Failed to open SSE stream: Forbidden` | Clients built on the MCP TypeScript SDK also send a `GET` after connecting, which needs the `get` permission. `kubescape-mcp-reader` in chart 1.42.0 has only `create` | With chart 1.42.0, add the `kubescape-mcp-stream` role from Step 2. In later chart versions, `kubescape-mcp-reader` includes `get` |

## Learn more

- [Storage reference for the MCP endpoint](https://github.com/kubescape/storage/blob/main/docs/features/mcp-endpoint.md): every tool, its arguments and errors, metrics and the audit log
- [Design proposal](https://github.com/kubescape/designs-and-proposals/blob/main/proposals/storage-mcp-endpoint.md)
- [Kubescape CLI as an MCP server](mcp-server.md)
