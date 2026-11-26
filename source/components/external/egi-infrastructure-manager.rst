EGI Infrastructure Manager (external deployments)
=================================================

Current endpoint(s)
-------------------

* https://im.egi.eu (external service)

Description
-----------

One-click deployment of any module in an external cloud: the Dashboard fills the Docker image in a TOSCA template and sends the user to the Infrastructure Manager,
where they select a pre-configured provider.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/external/dockerhub` (module image), TOSCA templates.

Used by
^^^^^^^

* :doc:`/components/core/dashboard`.

Deployment instructions
-----------------------

* TOSCA templates: https://github.com/grycap/tosca/blob/eosc_lot1/templates/ai4eosc_app.yaml and https://github.com/grycap/tosca/blob/eosc_lot1/templates/ai4eosc_vm.yaml
* IM docs: https://imdocs.readthedocs.io

Additional configuration
------------------------

* None.
