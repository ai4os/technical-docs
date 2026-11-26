Workload Management System (Nomad)
==================================

Current endpoint(s)
-------------------

* Nomad API (IFCA datacenter) monitored by TCP check on ``193.146.75.205:4646``. Other datacenters: internal, federated over WAN.
* User endpoints are served by a Traefik reverse proxy per datacenter (each datacenter serves its own domain).
* Datacenters: IFCA (Spain, two: AI4EOSC and iMagine), IISAS (Slovakia), INCD (Portugal), TUBITAK (Turkey), PNSC (Poland). INFN-CNAF hosts the PaaS tooling only.
* Current size: 50 GPUs, 4 THz CPU, 4 TB of disk.
* Map of datacenters: published in the platform overview of the user documentation.

Description
-----------

Federation of service providers that runs the platform workloads. Consul federates the datacenters and Nomad schedules the jobs from the same
control plane. Each datacenter has servers (distribute the workload) and clients (execute it); servers talk to each other over WAN.

* **Namespaces** map to VOs/projects and segregate resources, catalogs and configurations; nodes are tagged with the namespaces they serve.
* **Node types** (meta ``tags``): ``compute`` (persistent deployments), ``batch`` (premium GPUs for batch trainings), ``tryme`` (large disk, pre-pull all catalog images).
* **User jobs**: AI modules (standard or batch mode), tools (CVAT, FL servers, LLMs, dev environments), try-me jobs and snapshot jobs. Enriched with sidecar tasks (:doc:`/components/infrastructure/sidecar-tasks`).
* **System jobs**: Traefik (ingress), Docuum (LRU cleaning of Docker images), snapshot support, and in some cases PAPI/Dashboard.
* **Isolation**: tenant isolation at network level; inter-deployment traffic only through exposed, token-protected endpoints.
* No cluster autoscaling: demand is managed with Nomad queueing (jobs stay pending until resources are free).
* Self-healing: heartbeats, server redundancy and leader election.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/harbor`: image registry (and :doc:`/components/external/dockerhub`).
* :doc:`/components/infrastructure/paas-orchestration`: the Ansible roles are executed through TOSCA to create the VMs and configure Nomad/Consul.
* :doc:`/components/core/vault`, :doc:`/components/core/nextcloud`: credentials and storage injected by PAPI into the job spec.
* :doc:`/components/external/zenodo`: dataset downloads at job startup.

Used by
^^^^^^^

* :doc:`/components/core/papi`: only entry point to create/list/delete jobs.
* :doc:`/components/infrastructure/nomad-tests`: periodically validates nodes and marks non-compliant ones as ineligible.
* :doc:`/components/infrastructure/accounting`: takes snapshots of the jobs to compute usage.
* :doc:`/components/tools/dev-env`, :doc:`/components/tools/cvat`, :doc:`/components/tools/federated-learning`, :doc:`/components/tools/llm-deployment`, :doc:`/components/modules/deepaas`: workloads executed here.
* :doc:`/components/infrastructure/oscar`: inference alternative (persistent vs serverless).

Deployment instructions
-----------------------

* Ansible roles (servers, clients, Traefik, Docuum, ...): https://github.com/ai4os/ai4-ansible
* Nomad: https://developer.hashicorp.com/nomad — Consul: https://developer.hashicorp.com/consul — Traefik: https://doc.traefik.io/traefik/
* Adding a datacenter or nodes: see :doc:`/infrastructure/datacenters` and :doc:`/howtos/support-new-project`.

Additional configuration
------------------------

* New namespace per VO (e.g. ``ai4life``) and nodes serving it.
* Node metadata: namespace, tags (``compute``/``batch``/``tryme``), datacenter, GPU model.
* Constraints used by PAPI: node ``status=ready`` (passed tests), namespace served, node type; affinities for CPU-only jobs to avoid GPU nodes, namespace-exclusive nodes, and greener datacenters.
* Each datacenter must serve a distinct domain; at least one client must run Traefik.
