Tools catalog
=============

Current endpoint(s)
-------------------

* https://github.com/ai4os/tools-catalog (index of deployable tools)
* Dashboard: Tools catalog section.

Description
-----------

Repository that indexes the tools (platform-curated assets, unlike user-developed modules) and their metadata. Each tool needs a specialized
deployment workflow, so PAPI only lists the tools that appear in both this catalog and an internal list of "PAPI-ready" tools.

Current tools: Development Environment, CVAT, Flower and NVFLARE servers, self-deployed LLMs, AI4Life connector.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/modules/ai4-metadata`: tools use the same metadata schema as modules.

Used by
^^^^^^^

* :doc:`/components/core/papi`: Catalog router (``/catalog/tools``) and tool-specific ``user.yml`` configurations under ``/etc``.
* :doc:`/components/core/dashboard`: Tools catalog.

Deployment instructions
-----------------------

* Add the tool repository to the catalog and add its Nomad template and configuration to :doc:`/components/core/papi`.

Additional configuration
------------------------

* Refresh PAPI cache with ``GET /catalog/tools/refresh`` after changes.
