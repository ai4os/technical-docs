Authentication (Keycloak)
=========================

Current endpoint(s)
-------------------

* https://login.cloud.ai4eosc.eu (realm ``ai4eosc``, account console at https://login.cloud.ai4eosc.eu/realms/ai4eosc/account)
* Hosted at IFCA (OpenStack).

Description
-----------

Software-layer authentication for the whole platform (a new authentication system replaced the previous one in July 2025).
Keycloak brokers external identity providers (EGI Check-In, EduGAIN/MyAccessID, IFCA SSO, ORCID, GitHub/Google for subsequent logins only)
and assigns roles based on the provider and the user entitlements.

Roles combine an **access level** and a **Virtual Organization (VO)**, e.g. ``access:vo.ai4eosc.eu:ap-u``:

* non-registered: public catalog only.
* basic (``ap-0``): any registered user.
* intermediate (``ap-a``, ``ap-a1``, ``ap-b``): EduGAIN users; can try modules and use the public GenAI assets.
* full (``ap-d``, ``ap-u``): platform developers or members of supported projects.

The design follows the AARC Blueprint Architecture (single trusted broker, OIDC) so services do not deal with identity providers individually.
Access levels are aligned with the EOSC EU Node access policies.
Users not belonging to any project are placed in the AI4EOSC VO by default.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/external/identity-providers`: federated login.
* :doc:`/components/infrastructure/indigo-iam`: federated with Keycloak (OpenID Connect).

Used by
^^^^^^^

* :doc:`/components/core/dashboard`, :doc:`/components/core/papi`, :doc:`/components/mlops/mlflow` (custom login GUI),
  :doc:`/components/genai/llm-gateway` and :doc:`/components/genai/genai-chat`, :doc:`/components/core/harbor` (optional OIDC), :doc:`/components/core/nextcloud`.

Deployment instructions
-----------------------

* Upstream documentation: https://www.keycloak.org/documentation
* Custom RCIAM plugin: https://github.com/ai4os/keycloak-advanced-claim-to-rciam-membership
* .. todo:: Link the internal deployment/configuration instructions (realm export, mappers).

Additional configuration
------------------------

* One client per application and per environment (web origin, redirect URL).
* To onboard a project: create a VO group (e.g. ``vo.ai4life.eu``) or federate their IdP, and create the role mappings; add the new dashboard domain to the Dashboard client (:doc:`/howtos/support-new-project`).
* Utilities for user management (active users for downtime notifications, user statistics) are kept by the platform developers.
