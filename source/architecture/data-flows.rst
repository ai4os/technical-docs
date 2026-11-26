Data and request flows
======================

Model development
-----------------

#. User logs in (:doc:`Keycloak </components/core/keycloak>`) to the :doc:`Dashboard </components/core/dashboard>` and deploys a :doc:`development environment </components/tools/dev-env>`.
#. :doc:`PAPI </components/core/papi>` creates the Nomad job (:doc:`WMS </components/infrastructure/nomad>`), with the storage mounted by sidecars and secrets injected from :doc:`Vault </components/core/vault>`.
#. The user initializes a project with the :doc:`templates </components/modules/module-templates>`, integrates it with :doc:`DEEPaaS </components/modules/deepaas>` and edits the :doc:`metadata </components/modules/ai4-metadata>`; experiments are logged to :doc:`MLflow </components/mlops/mlflow>`.
#. The code is registered in the :doc:`module catalog </components/modules/module-catalog>`; :doc:`CI/CD </components/modules/cicd>` tests it, builds the image in :doc:`Harbor </components/core/harbor>`, notifies PAPI and OSCAR, archives releases in :doc:`Zenodo </components/external/zenodo>` and triggers :doc:`provenance </components/modules/provenance>`.

Model training
--------------

Persistent (standard) or batch deployments in Nomad. Datasets come from the mounted storage or are downloaded by DOI (:doc:`sidecar tasks </components/infrastructure/sidecar-tasks>`).
Batch logs are saved to the storage. Federated trainings use a :doc:`FL server </components/tools/federated-learning>` with tokens stored in Vault.

Model inference
---------------

* **Try-me**: CPU Nomad deployment exposing the :doc:`DEEPaaS UI </components/modules/deepaas-ui>`.
* **Persistent**: Nomad deployment with the DEEPaaS API.
* **Serverless**: OSCAR service; synchronous call or asynchronous through MinIO buckets (:doc:`OSCAR </components/infrastructure/oscar>`).
* **External**: EGI IM or EOSC EU Node (:doc:`external </components/external/egi-infrastructure-manager>`).

Storage access
--------------

Dashboard profile -> Nextcloud login flow -> credentials saved in Vault -> at deployment, PAPI injects them into the Nomad job -> Rclone sidecar mounts ``/storage``.

Metadata and provenance
-----------------------

``ai4-metadata.yml`` -> PAPI enrichment (source, license, dates, URLs) -> Dashboard; fragments from metadata, PAPI/accounting, MLflow and CI/CD -> provenance database -> RDF.

GenAI requests
--------------

Dashboard -> PAPI (API keys, assistant) or chat UI -> :doc:`LiteLLM federation </components/genai/llm-gateway>` -> leaf LiteLLM -> vLLM.
The documentation assistant retrieves chunks from Milvus (:doc:`/components/genai/ai-assistant`).
