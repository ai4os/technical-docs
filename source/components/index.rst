Components
==========

Technical description of each platform component. Every page follows the same structure:

* **Current endpoint(s)**: where the component is served today.
* **Description**: what it does and how it works.
* **Relations to other components**: what it depends on and what depends on it.
* **Deployment instructions**: links to code repositories and upstream documentation.
* **Additional configuration**: platform-specific settings and gotchas.

.. admonition:: Notes
   :class: note

   The authoritative list of endpoints is the one monitored by the status page (see :doc:`/components/services/status`).
   Unknown information is marked with ``todo`` boxes.

Core platform
-------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Software
   * - :doc:`Dashboard <core/dashboard>`
     - https://dashboard.cloud.ai4eosc.eu
     - Angular
   * - :doc:`Platform API <core/papi>`
     - https://api.cloud.ai4eosc.eu
     - FastAPI
   * - :doc:`Authentication <core/keycloak>`
     - https://login.cloud.ai4eosc.eu
     - Keycloak
   * - :doc:`Secrets <core/vault>`
     - https://secrets.services.ai4os.eu:8200
     - HashiCorp Vault
   * - :doc:`Storage <core/nextcloud>`
     - https://share.cloud.ai4eosc.eu
     - Nextcloud
   * - :doc:`Docker registry <core/harbor>`
     - https://registry.cloud.ai4eosc.eu
     - Harbor

Infrastructure
--------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Software
   * - :doc:`Workload Management System <infrastructure/nomad>`
     - ``193.146.75.205:4646`` (IFCA Nomad API)
     - Nomad, Consul, Traefik
   * - :doc:`Nomad tests <infrastructure/nomad-tests>`
     - none
     - Python
   * - :doc:`Accounting <infrastructure/accounting>`
     - none
     - Python scripts
   * - :doc:`Sidecar tasks <infrastructure/sidecar-tasks>`
     - none
     - Docker images
   * - :doc:`Inference (AIaaS) <infrastructure/oscar>`
     - https://inference.cloud.ai4eosc.eu
     - OSCAR, Knative, MinIO
   * - :doc:`AI pipelines <infrastructure/ai4compose>`
     - https://forge.flows.dev.ai4eosc.eu
     - Node-RED, Elyra
   * - :doc:`PaaS orchestration <infrastructure/paas-orchestration>`
     - https://paas.ai4eosc.eu
     - INDIGO PaaS, IM, TOSCA
   * - :doc:`Infrastructure authentication <infrastructure/indigo-iam>`
     - to be confirmed
     - INDIGO IAM

AI modules
----------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Software
   * - :doc:`Module catalog <modules/module-catalog>`
     - https://github.com/ai4os-hub
     - GitHub
   * - :doc:`Templates hub <modules/module-templates>`
     - https://templates.cloud.ai4eosc.eu
     - Cookiecutter
   * - :doc:`DEEPaaS API <modules/deepaas>`
     - per deployment
     - Python
   * - :doc:`DEEPaaS UI <modules/deepaas-ui>`
     - per deployment
     - Gradio
   * - :doc:`Metadata <modules/ai4-metadata>`
     - none (Python package)
     - JSON Schema
   * - :doc:`Provenance <modules/provenance>`
     - https://provenance.cloud.ai4eosc.eu
     - Spring, CARML, React
   * - :doc:`CI/CD <modules/cicd>`
     - https://jenkins.cloud.ai4eosc.eu
     - Jenkins, tox

Tools
-----

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Software
   * - :doc:`Tools catalog <tools/tools-catalog>`
     - https://github.com/ai4os/tools-catalog
     - GitHub
   * - :doc:`Development environment <tools/dev-env>`
     - per deployment
     - VS Code, JupyterLab, OpenCode
   * - :doc:`Data annotation <tools/cvat>`
     - per deployment
     - CVAT
   * - :doc:`Federated learning <tools/federated-learning>`
     - per deployment
     - Flower, NVFLARE
   * - :doc:`Self-deployed LLM <tools/llm-deployment>`
     - per deployment
     - vLLM, Open WebUI
   * - :doc:`AI4Life connector <tools/ai4life-connector>`
     - per deployment
     - DEEPaaS connector

MLOps
-----

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Software
   * - :doc:`Experiment tracking <mlops/mlflow>`
     - https://mlflow.cloud.ai4eosc.eu
     - MLflow
   * - :doc:`Drift monitoring <mlops/driftwatch>`
     - https://drift-watch.cloud.ai4eosc.eu
     - Driftwatch, Frouros

Generative AI
-------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Software
   * - :doc:`LLM gateway <genai/llm-gateway>`
     - https://vllm.cloud.ai4eosc.eu
     - LiteLLM, vLLM
   * - :doc:`GenAI chat <genai/genai-chat>`
     - https://genai.dev.ai4eosc.eu (API: https://genai-api.dev.ai4eosc.eu/docs)
     - to be documented
   * - :doc:`AI assistant <genai/ai-assistant>`
     - PAPI ``/llm/chat``
     - RAG
   * - :doc:`Vector database <genai/milvus>`
     - ``milvus.k8s.cloud.ai4eosc.eu``
     - Milvus, Attu

Cross-cutting services
----------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Software
   * - :doc:`Documentation <services/documentation>`
     - https://docs.ai4eosc.eu
     - Sphinx
   * - :doc:`Helpdesk <services/helpdesk>`
     - https://helpdesk.cloud.ai4eosc.eu
     - Zammad
   * - :doc:`Community <services/community>`
     - https://community.cloud.ai4eosc.eu
     - to be documented
   * - :doc:`Status <services/status>`
     - https://status.ai4eosc.eu
     - Upptime
   * - :doc:`Usage analytics <services/plausible>`
     - https://stats.cloud.ai4eosc.eu
     - Plausible
   * - :doc:`Code quality <services/sonarqube>`
     - to be confirmed
     - SonarQube
   * - :doc:`Dynamic DNS <services/nsupdate-dns>`
     - https://nsupdate.fedcloud.eu
     - external (EGI)
   * - :doc:`Reverse proxy <services/haproxy>`
     - IFCA entry point
     - HAProxy
   * - :doc:`GitOps <services/argocd>`
     - https://argocd.k8s.cloud.ai4eosc.eu
     - Argo CD
   * - :doc:`Grafana <services/grafana>`
     - https://grafana.k8s.cloud.ai4eosc.eu
     - Grafana
   * - :doc:`Environmental footprint <services/wattnet-greendigit>`
     - https://wattnet.eu
     - Wattnet, Scaphandre

External services
-----------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Component
     - Endpoint
     - Role
   * - :doc:`Identity providers <external/identity-providers>`
     - https://aai.egi.eu
     - federated login
   * - :doc:`Zenodo <external/zenodo>`
     - https://zenodo.org
     - archive and datasets
   * - :doc:`Docker Hub <external/dockerhub>`
     - https://hub.docker.com/u/ai4oshub
     - public image mirror
   * - :doc:`EGI Infrastructure Manager <external/egi-infrastructure-manager>`
     - https://im.egi.eu
     - external deployments
   * - :doc:`EOSC EU Node <external/eosc-eu-node>`
     - https://open-science-cloud.ec.europa.eu
     - external deployments
