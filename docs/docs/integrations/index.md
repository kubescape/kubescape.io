# Integrations

Kubescape works with developer tools, CI/CD systems, cloud providers, and other CNCF projects.

| Tool / Integration | Type | Documentation |
| --- | --- | --- |
| GitHub Actions | CI/CD | [Scan pull requests with the GitHub Action](github.md) |
| GitLab CI/CD | CI/CD | [Scan merge requests in GitLab pipelines](gitlab.md) |
| Visual Studio Code | IDE | [Scan manifests while you write them](vscode.md) |
| Lens | IDE | [View scan results in Lens](lens.md) |
| MCP clients, such as Cursor | IDE | [Query scan results through the MCP server](../mcp-server.md) |
| Amazon EKS | Cloud | [Scan EKS clusters](kubescape-integration-with-cloud-providers/amazon-web-services-integration.md) |
| Azure AKS | Cloud | [Scan AKS clusters](kubescape-integration-with-cloud-providers/azure-aks.md) |
| Google GKE | Cloud | [Scan GKE clusters](kubescape-integration-with-cloud-providers/google-cloud-services-integration.md) |
| GKE Autopilot | Cloud | [Run the node agent on Autopilot clusters](kubescape-integration-with-cloud-providers/running-armokubescape-node-agents-on-gke-autopilot-clusters.md) |
| Red Hat OpenShift | Platform | [Deploy the operator on OpenShift](../guides/deploying-on-openshift.md) |
| Prometheus | CNCF project | [Export scan results and node agent metrics](../operator/prometheus-integration.md) |
| Prometheus Alertmanager | CNCF project | [Send runtime threat alerts](../operator/runtime-threat-detection.md#prometheus-alertmanager) |
| OpenTelemetry | CNCF project | [Send telemetry to a collector](../operator/telemetry.md) |
| Headlamp | CNCF project | [View scan results in Headlamp](../operator/ui-with-headlamp.md) |
| Helm | CNCF project | [Scan Helm charts with the experimental Helm plugin](https://github.com/kubescape/helm-kubescape) |
| Copacetic | CNCF project | [Patch vulnerable container images](../architecture.md#5-image-patcher-copacetic-integration) |
| Inspektor Gadget | CNCF project | [Collect eBPF events for runtime detection](../operator/runtime-threat-detection.md#architecture) |
| Graylog | Logging | [Send runtime threat alerts to Graylog](../operator/runtime-threat-routing-to-graylog.md) |
