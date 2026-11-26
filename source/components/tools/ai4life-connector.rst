AI4Life connector
=================

Current endpoint(s)
-------------------

* Per-user deployment created from the AI4Life catalog in the Dashboard.

Description
-----------

Bridge (not a regular tool) that makes models of the AI4Life / BioImage Model Zoo catalog deployable for inference on the platform. It maps the AI4Life
standardized metadata to DEEPaaS input schemas so that external models behave like native modules.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* AI4Life/BioImage Model Zoo catalog (external), :doc:`/components/modules/deepaas`, :doc:`/components/infrastructure/nomad`.

Used by
^^^^^^^

* :doc:`/components/core/papi` (same deployment workflow as modules, without storage), :doc:`/components/core/dashboard` (AI4Life catalog; model IDs come from a YAML/JSON descriptor in the connector repository).

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4os-ai4life-loader

Additional configuration
------------------------

* ``model ID`` field selects the AI4Life model to deploy; options are extracted from the repository descriptor.
