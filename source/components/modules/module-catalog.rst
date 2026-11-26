Module catalog (Marketplace)
============================

Current endpoint(s)
-------------------

* GitHub organization hosting all modules: https://github.com/ai4os-hub
* Index repository (modules as Git submodules): https://github.com/ai4os-hub/modules-catalog
* Docker Hub mirror: https://hub.docker.com/u/ai4oshub
* Zenodo community: https://zenodo.org/communities/ai4eosc
* Reference module: https://github.com/ai4os-hub/ai4os-demo-app (exercises every platform feature; used for integration tests)
* Browsable in the Dashboard marketplace, e.g. https://dashboard.cloud.ai4eosc.eu/marketplace/modules/<module-name>

Description
-----------

AI modules are the main asset users produce and consume. A module is a GitHub repository (in ``ai4os-hub``) created from a template, exposing its
functionality through DEEPaaS and described by an ``ai4-metadata.yml`` file. The ``modules-catalog`` repository indexes every module as a Git submodule;
PAPI reads its ``.gitmodules`` file to list modules (cached).

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/modules/module-templates`, :doc:`/components/modules/deepaas`, :doc:`/components/modules/ai4-metadata`: structure and interfaces of every module.

Used by
^^^^^^^

* :doc:`/components/core/papi`: lists modules and reads their metadata.
* :doc:`/components/modules/cicd`: monitors the repositories and builds/validates every module.
* :doc:`/components/core/dashboard`: Marketplace.
* :doc:`/components/external/zenodo`: releases are archived with a DOI.

Deployment instructions
-----------------------

* To add a module to the catalog, a request is made in the ``modules-catalog`` repository (see the user documentation on how to develop a module).

Additional configuration
------------------------

* Catalog changes should trigger ``GET /catalog/modules/refresh`` in PAPI (done by CI/CD, requires a master token).
