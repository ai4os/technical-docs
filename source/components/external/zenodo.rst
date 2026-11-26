Zenodo
======

Current endpoint(s)
-------------------

* https://zenodo.org (AI4EOSC community: https://zenodo.org/communities/ai4eosc)
* Operated by CERN (external).

Description
-----------

Open-access repository used to archive module releases (DOI), host datasets and long-term model weights.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* None (external).

Used by
^^^^^^^

* :doc:`/components/modules/cicd`: archives GitHub releases in the community.
* :doc:`/components/core/papi`: ``/proxies/zenodo`` (cached search of datasets through a whitelisted API sub-route list).
* :doc:`/components/infrastructure/sidecar-tasks`: DOI downloads (also Data Europa, SeaNoe, HuggingFace, FigShare).

Deployment instructions
-----------------------

* Zenodo/GitHub integration: https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content

Additional configuration
------------------------

* Master token used by PAPI to avoid rate limiting; usage is restricted to authenticated platform users.
