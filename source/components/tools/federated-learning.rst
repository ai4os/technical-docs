Federated learning servers
==========================

Current endpoint(s)
-------------------

* Per-user deployments (Flower server, NVFLARE server with dashboard) created from the Dashboard.

Description
-----------

Self-deployable servers for federated learning. Clients can run in the platform or connect from outside.

* **Flower** (``ai4os-federated-server``): extended with token-based client-server authentication, new aggregation strategies (e.g. FedAvgOpt),
  server-side metric differential privacy with fixed clipping, and carbon-footprint monitoring (CodeCarbon) of the server and clients.
  Also monitors the divergence between client weights to detect poisoning clients (their token can be revoked). Selectable strategies: FedAvg, FedAvgM, FedMedian, FedProx, FedOpt, FedAdam, FedYogi and FedAvgOpt.
* **NVFLARE** (``ai4os-nvflare``): single task that downloads the startup kit and launches the server, plus a JupyterLab to interact with it;
  supports scheduling and public/private trainings.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/nomad`, :doc:`/components/core/vault` (client tokens, via a long-lived Vault token created by PAPI).

Used by
^^^^^^^

* :doc:`/components/core/papi` (Deployments router; deleting the tool deletes its secrets), :doc:`/components/core/dashboard` (shows tokens for clients).
* FL clients: user deployments in the platform (:doc:`/components/tools/dev-env`) or external VMs.

Deployment instructions
-----------------------

* Flower server: https://github.com/ai4os/ai4os-federated-server (client library ``ai4-flwr``: https://github.com/ai4os/ai4-flwr)
* NVFLARE: https://github.com/ai4os/ai4os-nvflare
* Frameworks: https://flower.ai/docs/ and https://nvflare.readthedocs.io

Additional configuration
------------------------

* Flower: rounds, minimum clients, aggregation strategy and parameters, metric DP, carbon monitoring.
* NVFLARE: dashboard credentials, start/end dates, public training flag.
* No storage is attached to FL servers.
