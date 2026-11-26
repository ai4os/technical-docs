LLM gateway (LiteLLM + vLLM)
============================

Current endpoint(s)
-------------------

* OpenAI-compatible API: https://vllm.cloud.ai4eosc.eu (persistent aliases ``AI4EOSC/default`` and ``AI4EOSC/default-embeddings``)
* Leaf nodes: https://ifca01-vllm.cloud.ai4eosc.eu and https://iisas01-vllm.cloud.ai4eosc.eu (both monitored by Upptime).
* ``eu01-vllm.cloud.ai4eosc.eu`` (EOSC EU Node leaf node; not monitored).

Description
-----------

Platform-wide LLM service, in three layers:

* **Infrastructure**: per datacenter, vLLM instances on GPU machines (one model per instance) exposed by a local LiteLLM proxy (HAProxy + LiteLLM leaf node).
* **API**: a federated LiteLLM instance aggregates all leaf nodes under one OpenAI-compatible gateway; authenticates API keys, load balances, tracks cost and logs.
  Users are grouped in LiteLLM teams by maximum access level, with daily per-user credit budgets, model-dependent credit costs and tokens/requests per minute limits.
* **Frontend**: see :doc:`/components/genai/genai-chat`.

Models (may be outdated): StarCoder2, Qwen3, Qwen3 embeddings, a small model, Magistral, OLMo 2 and SmolLM2. The RAG assistant uses Qwen3-Embedding-4B and
Mistral-Small-3.1-24B in the RAG assistant.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* GPU nodes at IFCA, IISAS and the EOSC EU Node (see :doc:`/infrastructure/datacenters`).

Used by
^^^^^^^

* :doc:`/components/core/papi`: creates users/teams/keys with a master token; RAG assistant generation.
* :doc:`/components/core/dashboard`: API key creation UI (via PAPI) and the AI assistant.
* :doc:`/components/genai/genai-chat`, :doc:`/components/tools/dev-env` (OpenCode/Continue code assistant), :doc:`/components/modules/provenance` (question answering) and end-user scripts.

Deployment instructions
-----------------------

* LiteLLM: https://docs.litellm.ai — vLLM: https://docs.vllm.ai
* .. todo:: Link the internal deployment recipes for the leaf nodes and the federated LiteLLM.

Additional configuration
------------------------

* Teams, budgets, rate limits and model cost tables in LiteLLM; PAPI migrates users between teams when their access level changes.
* Leaf nodes and models can be added per datacenter to scale a model; the federated LiteLLM load balances between leaf nodes hosting the same model.
