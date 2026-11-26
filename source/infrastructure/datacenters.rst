Federated datacenters
=====================

Datacenter inventory
--------------------

Nomad datacenters: **IFCA** (Spain; one datacenter for AI4EOSC and another for iMagine), **IISAS** (Slovakia), **INCD** (Portugal),
**TUBITAK** (Turkey) and **PNSC** (Poland). Total: 50 GPUs, 4 THz CPU and 4 TB disk (plus 50 TB of storage).
Additional EOSC EU Node resources have been added as a datacenter and for LLM serving.

Where the shared services run (may be outdated):

.. list-table::
   :header-rows: 1

   * - Provider
     - Hosts
   * - IFCA-CSIC (OpenStack)
     - Dashboard, Keycloak, PAPI, Jenkins, Nextcloud, LLM gateway and chat, Nomad cluster
   * - UPV/GRyCAP
     - OSCAR (``inference.cloud.ai4eosc.eu``) and MinIO
   * - INCD
     - Harbor, MLflow, Nomad cluster
   * - IISAS
     - Vault, vLLM leaf node, Nomad cluster
   * - INFN-CNAF
     - PaaS orchestration (``paas.ai4eosc.eu``)
   * - EOSC EU Node
     - vLLM leaf node (``eu01-vllm.cloud.ai4eosc.eu``)
   * - Kubernetes cluster (``*.k8s.cloud.ai4eosc.eu``)
     - Milvus, Attu, Argo CD, Grafana

OpenStack (Nova) endpoints of the main providers, monitored by Upptime:

* IFCA: https://api.cloud.ifca.es:5000/v3
* INCD: https://stratus.a.acnca.pt:5000/v3
* IISAS: https://cloud.ui.savba.sk:5000/v3

Node types (CPU, GPU)
---------------------

Nodes are tagged ``compute`` (persistent deployments), ``batch`` (premium GPUs for batch trainings) and ``tryme`` (large disk, image pre-pull),
and with the namespaces they serve. See :doc:`/components/infrastructure/nomad`.

Joining a datacenter to the federation
--------------------------------------

#. Provision machines (OpenStack through TOSCA + :doc:`PaaS orchestration </components/infrastructure/paas-orchestration>`, or manually).
#. Apply the Ansible roles (https://github.com/ai4os/ai4-ansible): Consul/Nomad servers and clients, Traefik system job, Docuum.
#. Assign a unique deployment domain to the datacenter and register it (:doc:`/infrastructure/networking`).
#. Label nodes (namespaces, tags) and verify with :doc:`/components/infrastructure/nomad-tests`.
#. Add the datacenter coordinates and PUE to PAPI (``/var``) for green scheduling.

Resource allocation policies
----------------------------

* No autoscaling; Nomad queues pending jobs.
* Max. 2 GPUs per user across all deployments.
* Nodes can serve one namespace exclusively or several (shared).
