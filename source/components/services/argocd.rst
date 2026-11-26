GitOps (Argo CD)
================

Current endpoint(s)
-------------------

* https://argocd.k8s.cloud.ai4eosc.eu (monitored by Upptime)

Description
-----------

GitOps manager of the platform Kubernetes cluster (``*.k8s.cloud.ai4eosc.eu``), which hosts the :doc:`Milvus </components/genai/milvus>` vector database
and the :doc:`Grafana </components/services/grafana>` monitoring.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* https://github.com/ai4os/k8s-gitops: Kubernetes manifests.

Used by
^^^^^^^

* Platform operators; the workloads in the Kubernetes cluster.

Deployment instructions
-----------------------

* https://argo-cd.readthedocs.io
* Manifests: https://github.com/ai4os/k8s-gitops
