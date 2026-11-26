Gateways and Virtual Organizations
==================================

Shared platform foundation
--------------------------

All gateways use the same platform: same :doc:`Platform API </components/core/papi>`, same :doc:`authentication </components/core/keycloak>`
and shared services (CI/CD, registry, MLflow, secrets, provenance, LLM). Each gateway is a dedicated :doc:`Dashboard </components/core/dashboard>` instance.

Current gateways:

* AI4EOSC: https://dashboard.cloud.ai4eosc.eu (interdisciplinary science)
* iMagine: https://dashboard.cloud.imagine-ai.eu (aquatic imaging and marine biodiversity)
* AI4Life: https://ai4life.cloud.ai4eosc.eu (bioimaging, genomics, drug discovery)
* KMD4EOSC: https://kmd4eosc.cloud.ai4eosc.eu (HPC data processing, Poland)
* Tutorials: https://tutorials.cloud.ai4eosc.eu (training events; no GPUs)

Other supported projects include FLUID-AI4EOSC.

Gateway customization
---------------------

* Color theme, links to the community documentation.
* Subset of the module catalog (e.g. only computer vision models for iMagine).
* VO-specific statistics.
* Optional community-specific AIaaS (OSCAR cluster, e.g. iMagine) and MLflow instance (https://mlflow.cloud.imagine-ai.eu).

Virtual Organizations and namespaces
------------------------------------

* Communities map to Keycloak groups (VOs, e.g. ``vo.imagine-ai.eu``). The platform roles are ``access:<vo>:<access-level>``.
* Each VO maps to a Nomad namespace; nodes declare which namespaces they serve. Secrets are partitioned by VO in Vault.
* Terms *VO* and *gateway* are used interchangeably.

Resource sharing between projects
---------------------------------

Nodes can serve a single namespace exclusively or be shared between projects (wildcard nodes). PAPI prefers namespace-exclusive nodes when scheduling.
See :doc:`/howtos/support-new-project` for the onboarding steps.
