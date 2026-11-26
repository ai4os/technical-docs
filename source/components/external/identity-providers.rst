Identity providers
==================

Current endpoint(s)
-------------------

* EGI Check-In: https://aai.egi.eu
* EduGAIN via MyAccessID: https://edugain.org
* IFCA SSO: https://sso.ifca.es
* ORCID, GitHub, Google (only for subsequent logins of already registered users).

Description
-----------

External identity providers federated by :doc:`/components/core/keycloak`. EduGAIN grants intermediate access; EGI Check-In grants the VO roles of the
member's projects (e.g. ``vo.imagine-ai.eu``) and therefore full access.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* None (external).

Used by
^^^^^^^

* :doc:`/components/core/keycloak`.

Deployment instructions
-----------------------

* Per-provider client registration is done in Keycloak (see its documentation).

Additional configuration
------------------------

* Role mappings per provider and VO (see :doc:`/architecture/authentication`).
