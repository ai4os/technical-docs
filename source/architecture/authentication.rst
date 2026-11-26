Authentication and authorization
================================

Two systems are used:

* **Infrastructure layer**: :doc:`INDIGO IAM </components/infrastructure/indigo-iam>` for the PaaS orchestration tools.
* **Software layer**: :doc:`Keycloak </components/core/keycloak>` for the whole platform software stack.

Identity providers
------------------

Keycloak federates EGI Check-In, EduGAIN (MyAccessID), IFCA SSO and ORCID. GitHub and Google are only accepted for subsequent logins. See :doc:`/components/external/identity-providers`.

Realms, clients and groups
--------------------------

* Realm ``ai4eosc``; one client per component and environment (development and production use different clients).
* Groups per VO; roles derived from the identity provider and user entitlements.

Token flow
----------

#. The Dashboard (or any client) authenticates the user against Keycloak and receives an OAuth2 JWT.
#. The token is sent to :doc:`PAPI </components/core/papi>` that verifies signature (keys retrieved from Keycloak), audience, issuer and expiry.
#. User info and per-VO access levels are extracted from the roles.
#. PAPI uses the JWT to log into :doc:`Vault </components/core/vault>` for secrets operations.

User access levels
------------------

Aligned with the EOSC EU Node access policies (Observer, Explorer, Collaborator, Investigator).

.. list-table::
   :header-rows: 1

   * - Level
     - Roles
     - Granted to
     - Main permissions
   * - Non-registered
     - none
     - anyone
     - browse public catalogs and docs
   * - Basic
     - ``ap-0``
     - any registered user
     - same as non-registered
   * - Intermediate
     - ``ap-a``, ``ap-a1``, ``ap-b``
     - EduGAIN users (any, employed, employed researchers)
     - try modules, platform GenAI assets
   * - Full
     - ``ap-d``, ``ap-u``
     - developers, project members
     - develop, train and deploy; storage; all PAPI routes
