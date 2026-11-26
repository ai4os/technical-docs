AI assistant (documentation RAG)
================================

Current endpoint(s)
-------------------

* PAPI route ``POST /llm/chat`` (https://api.cloud.ai4eosc.eu/docs), used by the Dashboard "Ask AI" button.
* The documentation build embeds a link to the assistant agent of the GenAI chat (``ai_agent_id`` in the docs ``conf.py``).

Description
-----------

Retrieval Augmented Generation workflow implemented inside PAPI: a daily cron job scrapes a predefined set of documentation pages (Scrapy), computes
embeddings (Qwen3-Embedding-4B) of their chunks, and stores them in a Milvus vector database (one collection per page; page hashes avoid recomputing; removed
pages are deleted). At query time the question is embedded, the closest chunks are retrieved (cosine similarity, HNSW) and injected in the prompt of the generative model
(Mistral-Small-3.1-24B), streaming the answer.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/genai/llm-gateway` (embeddings and chat), :doc:`/components/genai/milvus` (vector database), :doc:`/components/services/documentation` (source).

Used by
^^^^^^^

* :doc:`/components/core/papi`, :doc:`/components/core/dashboard`, and the documentation agent of :doc:`/components/genai/genai-chat`.

Deployment instructions
-----------------------

* Code: part of https://github.com/ai4os/ai4-papi

Additional configuration
------------------------

* The list of pages to scrape lives in PAPI's configuration.
