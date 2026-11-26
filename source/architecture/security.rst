Security and privacy
====================

Network segmentation
--------------------

* Tenant isolation between user deployments at network level; inter-deployment access only through exposed, token-protected endpoints (Traefik).
* IDE endpoints are password protected.
* PAPI authenticates to the Nomad server with mounted TLS certificates.

Secrets management
------------------

User secrets live in :doc:`Vault </components/core/vault>`, injected only at runtime into the user's deployment. Master tokens (Jenkins -> PAPI,
provenance -> PAPI, PAPI -> LiteLLM) are stored as secrets of the calling system.
The Dashboard runs fully client-side, so master tokens for external services are never sent to it: they are used through the :doc:`PAPI proxies </components/core/papi>`.

Access control checks in PAPI
-----------------------------

* Docker images must come from the organization projects (prevents deploying arbitrary external images).
* Resource limits per access level and VO; max. 2 GPUs per user.
* Strong password required for authenticated endpoints.
* Snapshot ownership verified before redeployment.

Data privacy
------------

* Data minimization: uploaded data is kept only in the user space; when a deployment ends, locally cached data on the compute nodes (including synchronized external datasets) is removed.
* Audit log: every user-facing action goes through PAPI, which provides a centralized log (job submissions, lifecycle events, secret creation/revocation, catalog interactions).
* Credential rotation is not enforced; users can set a secret lifetime and revoke secrets at any time.
* Chats and knowledge bases are erased immediately upon deletion.
* Privacy-friendly analytics (:doc:`Plausible </components/services/plausible>`).
* Federated learning with token authentication and server-side differential privacy for data that cannot leave its owner.
* Provenance relies on a collaborative trust model (user-provided run identifiers can theoretically be spoofed).

Compliance
----------

* Access levels aligned with the EOSC EU Node access policies; federated learning and data staying with its owner support GDPR-driven constraints.
* Static code analysis (Bandit, SonarQube) in CI/CD.
