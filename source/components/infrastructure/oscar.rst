Inference infrastructure (OSCAR)
================================

Current endpoint(s)
-------------------

* AI4EOSC: https://inference.cloud.ai4eosc.eu (UI at ``/ui``, synchronous calls at ``/run/<service>``)
* iMagine: https://inference-walton.cloud.imagine-ai.eu
* MinIO console (UPV/GRyCAP provider): https://console-minio-inference.cloud.ai4eosc.eu
* Provider: UPV/GRyCAP (the Upptime entry is named "OSCAR - Provider UPV/GRyCAP").

Description
-----------

Serverless AI-as-a-Service (AIaaS) based on OSCAR, on top of Kubernetes and Knative. Services are created from an FDL (Functions Definition Language)
file and run a module's ``deepaas-cli predict`` command (requires DEEPaaS >= 2.5).

* **Synchronous**: JSON payload with base64-encoded files (``oscar-files`` field).
* **Asynchronous**: upload to the service MinIO input bucket, result saved to the output bucket.
* Components: OSCAR Manager, Kubernetes API, Knative (sync execution), FaaS Supervisor, MinIO.
* Metrics with kube-state-metrics, GoAccess and Prometheus; acceptance tests with Robot framework.
* Services created from PAPI are prefixed ``ai4papi-`` and created under a single namespace per VO.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/paas-orchestration`: clusters are provisioned with the Infrastructure Manager/TOSCA.
* :doc:`/components/core/harbor` / :doc:`/components/external/dockerhub`: module images.
* :doc:`/components/modules/deepaas`: the CLI is used to run the inference.

Used by
^^^^^^^

* :doc:`/components/core/papi`: Inference router (OSCAR Python client).
* :doc:`/components/modules/cicd`: webhook so that new module images are pulled in all OSCAR nodes (mitigates cold starts).
* :doc:`/components/infrastructure/ai4compose`: pipelines invoke OSCAR services.
* :doc:`/components/mlops/driftwatch`: drift can be monitored for modules deployed here.

Deployment instructions
-----------------------

* OSCAR: https://github.com/grycap/oscar — docs: https://docs.oscar.grycap.net
* TOSCA templates: https://github.com/grycap/tosca and https://baltig.infn.it/ai4eosc/tosca-templates
* OSCAR examples: https://github.com/grycap/oscar/tree/master/examples

Additional configuration
------------------------

* Dedicated cluster per community (e.g. iMagine) with its own namespace/MinIO.
* No GPU nodes available in the current AIaaS cloud.
* To support a new VO in OSCAR (optional step), see :doc:`/howtos/support-new-project`.
