PaaS orchestration and provisioning
===================================

Current endpoint(s)
-------------------

* https://paas.ai4eosc.eu (Orchestrator Dashboard; hosted at INFN-CNAF).

Description
-----------

INDIGO PaaS Orchestration system used to deploy platform components (WMS, AIaaS, storage, ...) across the IaaS of the federated cloud providers
using TOSCA templates. Microservices:

* **Orchestrator** and **Orchestrator Dashboard** (Flask, MySQL): user interface to manage and monitor deployments.
* **Infrastructure Manager (IM)**: submits deployments to the proper cloud provider.
* **AI-Ranker** (Kafka): ranks providers combining predicted deployment success and creation time.
* **Federation Registry** (FastAPI, Neo4j): configuration database of the dynamic federation and SLAs.
* **Federated service catalogue**, **monitoring & metering system** and **TOSCA topologies repository**.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/indigo-iam`: authentication.
* Cloud/HPC providers: register service/resource metadata and push/pull metrics.

Used by
^^^^^^^

* :doc:`/components/infrastructure/nomad` (Ansible via TOSCA), :doc:`/components/infrastructure/oscar` (clusters via IM), storage.
* Platform operators ("PaaS operator").

Deployment instructions
-----------------------

* Orchestrator: https://github.com/infn-datacloud/orchestrator
* TOSCA templates: https://baltig.infn.it/ai4eosc/tosca-templates and https://github.com/grycap/tosca
* Infrastructure Manager docs: https://imdocs.readthedocs.io

Additional configuration
------------------------

* This layer is independent from PAPI: PAPI does not interact with it.
