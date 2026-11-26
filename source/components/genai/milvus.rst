Vector database (Milvus)
========================

Current endpoint(s)
-------------------

* Milvus: ``milvus.k8s.cloud.ai4eosc.eu`` port 443 (monitored by Upptime with a TCP check)
* Attu (Milvus UI): https://attu.k8s.cloud.ai4eosc.eu (returns 200 or 401 when healthy)
* Served under the ``k8s.cloud.ai4eosc.eu`` domain, shared with :doc:`/components/services/argocd` and :doc:`/components/services/grafana`.

Description
-----------

Vector database storing the embeddings of the documentation (one collection per page) for the RAG assistant, and the knowledge collections (public and private)
of the :doc:`GenAI chat </components/genai/genai-chat>`.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* None identified.

Used by
^^^^^^^

* :doc:`/components/genai/ai-assistant` (through :doc:`/components/core/papi`: embedding insertion and similarity search).
* :doc:`/components/genai/genai-chat`: knowledge collections.

Deployment instructions
-----------------------

* Milvus: https://milvus.io/docs — Attu: https://github.com/zilliztech/attu
* Kubernetes manifests (GitOps repository used by :doc:`Argo CD </components/services/argocd>`): https://github.com/ai4os/k8s-gitops

Additional configuration
------------------------

* HNSW indexes with cosine similarity; one collection per documentation page.
