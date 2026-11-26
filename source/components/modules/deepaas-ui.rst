DEEPaaS UI
==========

Current endpoint(s)
-------------------

* Served per deployment as a sidecar (post-start) task of module deployments and as the single exposed endpoint of try-me deployments.

Description
-----------

Gradio-based UI that is generated automatically from the DEEPaaS API: it reads the inference route specification (input/output JSON schemas) and the
metadata route to build the interface. Shows a warning when launched inside a try-me deployment (low-resource environment).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/modules/deepaas`: API specification and metadata.

Used by
^^^^^^^

* :doc:`/components/infrastructure/nomad`: runs it as a sidecar task; templates come from :doc:`/components/core/papi`.
* End users trying modules (:doc:`/components/core/dashboard` "try me" button).

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/deepaas_ui
* Gradio: https://www.gradio.app

Additional configuration
------------------------

* Needs the URL of the DEEPaaS API of the same deployment.
