# Kubescape CLI as an MCP Server in Cursor

Kubescape exposes its Kubernetes security findings through an MCP (Model Context Protocol) server bundled inside the CLI. When you register this server in Cursor or Claude Desktop, the IDE can query live vulnerability and configuration data directly from your connected clusters.

To let an agent that runs inside the cluster read Kubescape's results with its own ServiceAccount, use the [in-cluster MCP endpoint](mcp-endpoint.md) instead.

### High Level Diagram

```mermaid
flowchart LR
    subgraph IDE["Cursor / Claude Desktop"]
        UI["Chat / Tooling Panel"]
        MCPClient["MCP Client Runtime"]
    end

    UI -->|MCP request| MCPClient

    MCPClient -->|stdio| KubescapeCLI

    subgraph KubescapeCLIGroup["Kubescape CLI"]
        KubescapeCLI["kubescape mcpserver"]
        MCPHandlers["Tool & Resource Handlers"]
    end

    KubescapeCLI -->|Go MCP server| MCPHandlers
    MCPHandlers -->|client-go / protobuf| KubeAPI["Kubernetes API Server"]

    KubeAPI -->|CRD reads| KubescapeCRDs["Kubescape CRDs\nVulnerabilityManifest\nWorkloadConfigurationScan"]

    subgraph Cluster["Kubernetes Cluster"]
        KubescapeOperator["Kubescape Operator"]
        KubescapeOperator -->|publishes| KubescapeCRDs
        KubeAPI
    end

    classDef grey fill:#f5f5f5,stroke:#ccc,color:#333;
    classDef blue fill:#e8f1fb,stroke:#337ab7,color:#1a4876;
    class IDE blue
    class MCPClient,KubescapeCLI,MCPHandlers grey
    class Cluster blue
```


## Prerequisites
- `kubescape` CLI (a release that includes the `mcpserver` command, beyond `v3.0.44`).
- Cursor version or Claude Desktop with MCP support enabled
- For the tools that read stored scan results: a reachable cluster with the Kubescape operator deployed and writing `VulnerabilityManifest`, `WorkloadConfigurationScan` and `ContainerProfile` resources. The live scan tools only need cluster access, and the local tools need no cluster (see [Available MCP Tools](#available-mcp-tools)).
- Local credentials for the cluster (`KUBECONFIG` or in-cluster context) allowing read access to Kubescape CRDs.

Looking for a walkthrough that ends with an assistant answering "What should I fix first?" from your scanned cluster? Follow [What should I fix first?](guides/what-should-i-fix-first.md).

## Setup Steps
1. **Install Kubescape CLI**
   ```bash
   curl -s https://raw.githubusercontent.com/kubescape/kubescape/master/install.sh | /bin/bash
   ```

2. **Register the server in Cursor**
   Add (or update) your `.cursor/mcp.json` configuration:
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
   Restart Cursor or Claude Desktop to pick up the new MCP integration.

<!-- Screenshot placeholder: Cursor MCP configuration -->

## Available MCP Tools
The server in Kubescape v4.0.21 exposes 37 tools. What each one needs:

**Stored scan results (needs the Kubescape operator)**

- `list_vulnerability_manifests` — Enumerates vulnerability manifests, filtered by `level` (`image`, `workload`, or `both`). Returns metadata and template URIs such as `kubescape://vulnerability-manifests/<ns>/<name>`.
- `list_vulnerabilities_in_manifest` — Lists CVEs contained within a specific manifest.
- `list_vulnerability_matches_for_cve` — Narrows down to workload/image matches for a given CVE.
- `list_sboms` / `list_sbom_packages` — Discover the image SBOMs stored in the cluster, then list the packages of one (name, version, type, purl, licenses), filtered by `name` or `package_type` and returned a page at a time.
- `list_configuration_security_scan_manifests` — Discovers configuration scan manifests per namespace.
- `get_configuration_security_scan_manifest` — Retrieves the full configuration scan payload for a workload.
- `list_configuration_security_scan_summaries` — Lists the failed controls of each scanned resource, with the number of controls by status. Summaries are stored on every install, while the full manifests behind `get_configuration_security_scan_manifest` are stored only when continuous scanning is enabled.
- `list_container_profiles` / `get_container_profile` — Discover and read the runtime container profiles recorded for workloads.
- `get_configuration_drift` — Compares a workload's runtime container profile with its manifest and suggests hardening patches (for example `readOnlyRootFilesystem`, dropped capabilities).
- `analyze_vulnerability_exposure` — Ranks known image vulnerabilities by how reachable each workload is (NetworkPolicy ingress and Service/Ingress/Gateway exposure).

**Live cluster scans and analysis (needs cluster access)**

- `run_framework_security_scan` — Scans the cluster against a framework (for example `nsa`, `mitre`) and returns the failed resources and the compliance score.
- `run_rbac_security_scan` / `run_network_security_scan` — Scan only over-permissive RBAC bindings, or only ingress/egress policies.
- `scan_controls` — Scans the cluster for specific control IDs (for example `C-0012`).
- `scan_workload` — Scans one named workload, such as a single Deployment. With `path` it scans the workload from local manifests instead, without a cluster.
- `scan_resource_slice` — Fetches a page of resource manifests of one kind for subsequent analysis. It does not evaluate controls.
- `predict_pss_compliance` — Predicts which workloads in a namespace would fail a Pod Security Standards level.
- `analyze_rbac_escalation_paths` — Finds the privilege-escalation paths reachable from a ServiceAccount, User or Group.
- `analyze_network_reachability` — Checks whether one pod can reach another, taking every NetworkPolicy into account.
- `analyze_service_exposure` — Reports whether a Service is reachable from outside the cluster, and how.
- `detect_secret_exposure` (alias `analyze_secret_exposure`) — Looks for plain-text credentials in workload environment variables and ConfigMaps.
- `analyze_mutating_admission_policy_impact` — Shows which MutatingAdmissionPolicies would change a given resource.
- `dry_run_remediation` — Validates a patch you supply (`patch_json`) for a cluster resource and dry-runs it against the API server.

**Local files and the policy library (no cluster needed)**

- `scan_local_iac` / `scan_local_iac_controls` — Scan local YAML, Helm charts or Kustomize directories, either with a full framework or for specific control IDs.
- `apply_remediation` — Computes the YAML fix for failed controls in local files or in an existing scan report.
- `verify_remediation` — After you apply the changes from `apply_remediation` to the local files, rescans them and reports for each item whether it is resolved, still failing or unverified.
- `diff_reports` — Compares two Kubescape JSON scan reports and reports what changed.
- `list_frameworks` / `list_controls` — List the frameworks and controls you can scan with.
- `validate_scan_selection` — Checks, without scanning, how control IDs and framework section numbers (for example `CIS-3.1.1`) resolve, and reports the unknown, ambiguous and duplicate ones.
- `list_admission_policies` — Lists the ValidatingAdmissionPolicies in Kubescape's built-in CEL policy library.
- `create_admission_policy_binding` — Generates a ValidatingAdmissionPolicyBinding manifest for a policy in that library. It returns the YAML and does not apply anything to a cluster.
- `evaluate_cel_rule` — Evaluates a CEL expression against a JSON resource.

The full parameter reference is in the [MCP server documentation](https://github.com/kubescape/kubescape/blob/master/docs/mcp-server.md) in the Kubescape repository.

Each response is returned as JSON text content, ready for follow‑up parsing in Cursor or downstream automations.

![Kubescape MCP vulnerability chat example](../assets/mcp-vuln-chat.png)

## Resource Templates
- `kubescape://vulnerability-manifests/{namespace}/{manifest_name}/cve_list` — Provides CVE inventory for a manifest.
- `kubescape://vulnerability-manifests/{namespace}/{manifest_name}/cve_details/{cve_id}` — Surfaces match details for a specific CVE.
- `kubescape://configuration-manifests/{namespace}/{manifest_name}` — Returns the full configuration scan document.

When Cursor accesses a template URI, the server pulls the corresponding CRD from the cluster and serializes it to JSON.

## Operational Notes
- The server disables client-go rate limiting and enforces protobuf content to lower latency to the cluster.
- Namespace defaults: when no namespace is supplied, the tools that list objects (`list_vulnerability_manifests`, `list_sboms`, `list_configuration_security_scan_manifests`, `list_configuration_security_scan_summaries`, `list_container_profiles`) read every namespace, the tools that read one vulnerability manifest or SBOM read `kubescape`, and `get_configuration_security_scan_manifest` and `get_container_profile` look the name up in every namespace. You can provide a specific namespace in each call.
- The MCP server exits when the hosting terminal session closes; restart it before opening Cursor if needed.

## Troubleshooting
- **Server fails to start**: verify the cluster credentials and that the Kubescape CRDs exist (`kubectl api-resources | grep vulnerabilitymanifest`).
- **Empty tool responses**: ensure the operator has published manifests and that the namespace filter matches the workloads you expect.
- **Cursor cannot reach the server**: confirm the binary path in `.cursor/mcp.json` and that the terminal running `kubescape mcpserver` is still active.

