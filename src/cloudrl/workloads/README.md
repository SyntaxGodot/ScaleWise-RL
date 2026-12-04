# `cloudrl.workloads`

**Layer:** Domain (Phase 2). **Depends on:** `numpy`, `pandas`.

This module generates and loads the requests that hit the cluster.

## Workload Types

1. **Trace Loaders**: Real-world data (Google Cluster, Azure Public Dataset).
2. **Synthetic**: Generated on the fly (Poisson, Diurnal, Burst).
3. **Transforms**: Modify traces (scale up, change speed, shuffle tenants).