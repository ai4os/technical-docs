Reverse proxy (HAProxy)
=======================

Current endpoint(s)
-------------------

* Public entry point of the components hosted at IFCA (``api.cloud.ai4eosc.eu``, ``dashboard.cloud.ai4eosc.eu``, ``vllm.cloud.ai4eosc.eu``, ...).
* Per-datacenter Traefik proxies for user deployments are described in :doc:`/components/infrastructure/nomad`.

Description
-----------

HAProxy instance hosted in a separate VM of the same OpenStack project as PAPI. Handles SSL termination, TLS certificates (Let's Encrypt, generated automatically for new domains)
and forwards decrypted HTTP traffic to the components (PAPI container, Dashboard, LLM routing endpoints).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/services/nsupdate-dns` for domain names.

Used by
^^^^^^^

* :doc:`/components/core/papi`, :doc:`/components/core/dashboard`, :doc:`/components/genai/llm-gateway`.

Deployment instructions
-----------------------

* HAProxy: https://docs.haproxy.org
* .. todo:: Link the internal configuration (ACLs per domain).

Additional configuration
------------------------

* Add each new gateway domain here (see :doc:`/howtos/support-new-project`).
