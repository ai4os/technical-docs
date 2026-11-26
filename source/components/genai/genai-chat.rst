GenAI chat
==========

Current endpoint(s)
-------------------

* New GenAI UI: https://genai.dev.ai4eosc.eu (released 2026-11-16)
* New GenAI API: https://genai-api.dev.ai4eosc.eu/docs
* Legacy Open WebUI chat ("LLM4EOSC Chat"): https://chat.cloud.ai4eosc.eu
* All three are monitored by Upptime.

Description
-----------

Web chat to use the platform GenAI assets: LLMs (model cards with capabilities, token cost and status), generalist agents (``default`` and others with
``beta``/``alpha``/``production`` status), public knowledge collections and private knowledge bases (collections of user documents that ground the answers),
file and image upload. Requires intermediate access level. Deleting chats or knowledge bases immediately wipes the data.

Agents and MCP servers deployment by users is not yet available ("coming soon").

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/genai/llm-gateway`: models and embeddings; the previous UI used a single privileged, unlimited token.
* :doc:`/components/genai/milvus`: storage of knowledge collections.
* :doc:`/components/core/keycloak`: authentication.

Used by
^^^^^^^

* End users.

Deployment instructions
-----------------------

* Legacy Open WebUI: https://docs.openwebui.com (hosted at IFCA).
* https://github.com/ai4os/genai-ui

Additional configuration
------------------------

* https://github.com/ai4os/platform-agents
* https://github.com/ai4os?q=knowledge&type=all&language=&sort=
