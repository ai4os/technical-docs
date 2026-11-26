Self-deployed LLM
=================

Current endpoint(s)
-------------------

* Per-user deployment created from the Dashboard (LLM catalog or Tools catalog).

Description
-----------

Dedicated vLLM backend and/or Open WebUI frontend. Small or quantized models only (deployments are restricted to NVIDIA T4 16GB GPUs so that
large GPUs are not diverted from training). Users are admins of their own Open WebUI (Knowledge Bases, Functions/agents).

The model list is a whitelist of HuggingFace models stored in the PAPI repository. Gated models need the user HuggingFace token,
linked from the Dashboard profile with the HuggingFace OAuth flow.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/infrastructure/nomad`; vLLM task launched as prestart with a monitoring sidecar so the UI only starts when vLLM is reachable; a sidecar creates the Open WebUI admin account.
* HuggingFace Hub (external).

Used by
^^^^^^^

* :doc:`/components/core/papi`, :doc:`/components/core/dashboard` (LLM catalog).
* Optionally the UI can be pointed to an external OpenAI-compatible endpoint (e.g. the platform :doc:`/components/genai/llm-gateway`).

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4os-llm
* vLLM: https://docs.vllm.ai — Open WebUI: https://docs.openwebui.com

Additional configuration
------------------------

* Deployment type (``both``, ``vllm``, ``open-webui``), model, UI credentials, optional HF token and optional external API URL/key.
