Status monitoring (Upptime)
===========================

Current endpoint(s)
-------------------

* https://status.ai4eosc.eu
* Source and configuration: https://github.com/AI4EOSC/status (``.upptimerc.yml``)

Description
-----------

Upptime instance (GitHub Actions + GitHub Pages) that checks the reachability of the platform endpoints. Downtime and maintenance notifications are created
as issues in the status repository and shown in the Dashboard. Each monitored site has an assignee responsible for it.
The :doc:`PAPI test suite </development/testing>` is a deeper status check as it validates internal component behavior.

Check types: HTTP (default), TCP ping (Milvus, Nomad) and ``globalping`` from Western Europe for some endpoints (to avoid false-positive downtime alerts;
not used globally to avoid running out of free credits). Some endpoints accept ``200`` or ``401`` as healthy (MLflow, Attu).

Monitored endpoints
^^^^^^^^^^^^^^^^^^^

This list is the authoritative list of monitored platform endpoints.

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Group
     - Endpoint
     - Assignee(s) (GitHub)
   * - Homepage / docs
     - https://ai4eosc.eu, https://docs.ai4eosc.eu
     - alvarolopez, IgnacioHeredia
   * - Dashboards
     - https://dashboard.cloud.ai4eosc.eu, https://dashboard.cloud.imagine-ai.eu, https://ai4life.cloud.ai4eosc.eu, https://kmd4eosc.cloud.ai4eosc.eu, https://tutorials.cloud.ai4eosc.eu
     - MartaOB
   * - Platform API
     - https://api.cloud.ai4eosc.eu
     - IgnacioHeredia
   * - GenAI
     - https://chat.cloud.ai4eosc.eu, https://genai.dev.ai4eosc.eu, https://genai-api.dev.ai4eosc.eu/docs
     - alvarolopez, MartaOB
   * - LiteLLM
     - https://vllm.cloud.ai4eosc.eu (federated), https://ifca01-vllm.cloud.ai4eosc.eu, https://iisas01-vllm.cloud.ai4eosc.eu
     - sftobias
   * - Milvus and Attu
     - ``milvus.k8s.cloud.ai4eosc.eu:443``, https://attu.k8s.cloud.ai4eosc.eu
     - sftobias
   * - Template generator
     - https://templates.cloud.ai4eosc.eu
     - vykozlov
   * - Storage
     - https://share.cloud.ai4eosc.eu
     - mariojmdavid
   * - MLflow
     - https://mlflow.cloud.ai4eosc.eu, https://mlflow.cloud.imagine-ai.eu
     - vykozlov, lisanaberberi
   * - CI/CD
     - https://jenkins.cloud.ai4eosc.eu
     - IgnacioHeredia, vykozlov
   * - Provenance
     - https://provenance.cloud.ai4eosc.eu
     - IgnacioHeredia, pedro-predictia
   * - Helpdesk and community
     - https://helpdesk.cloud.ai4eosc.eu, https://community.cloud.ai4eosc.eu
     - vykozlov
   * - Argo CD, Grafana
     - https://argocd.k8s.cloud.ai4eosc.eu, https://grafana.k8s.cloud.ai4eosc.eu
     - sftobias
   * - Registry
     - https://registry.cloud.ai4eosc.eu
     - jprmachado
   * - Secrets
     - https://secrets.services.ai4os.eu:8200
     - tdviet
   * - Nomad (IFCA)
     - ``193.146.75.205:4646`` (TCP)
     - Sftobias
   * - OSCAR and MinIO (UPV/GRyCAP)
     - https://inference.cloud.ai4eosc.eu, https://console-minio-inference.cloud.ai4eosc.eu
     - gmolto, SergioLangaritaBenitez
   * - OpenStack providers
     - https://api.cloud.ifca.es:5000/v3 (IFCA), https://stratus.a.acnca.pt:5000/v3 (INCD), https://cloud.ui.savba.sk:5000/v3 (IISAS)
     - aidaph, mariojmdavid, tdviet

Not monitored (so not listed above): Keycloak, Driftwatch, Node-RED, Plausible and the Zammad/Community backends.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* Probes the public endpoints of the platform components.

Used by
^^^^^^^

* :doc:`/components/core/dashboard`: notifications section (read status tracked with cookies).

Deployment instructions
-----------------------

* Upptime: https://upptime.js.org

Additional configuration
------------------------

* Add each new component endpoint to ``.upptimerc.yml`` with an assignee, and use ``globalping`` if the endpoint is flaky from GitHub runners.
