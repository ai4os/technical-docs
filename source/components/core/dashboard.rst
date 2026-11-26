Dashboard
=========

Current endpoint(s)
-------------------

* AI4EOSC: https://dashboard.cloud.ai4eosc.eu
* iMagine: https://dashboard.cloud.imagine-ai.eu
* AI4Life: https://ai4life.cloud.ai4eosc.eu
* KMD4EOSC: https://kmd4eosc.cloud.ai4eosc.eu
* Tutorials: https://tutorials.cloud.ai4eosc.eu
* Development: https://dashboard.dev.ai4eosc.eu
* Usage metrics (Plausible): https://stats.cloud.ai4eosc.eu

Description
-----------

Single-page application (Angular, Angular Material) that is the main user entry point to the platform.
It is stateless and uses :doc:`/components/core/papi` as its only backend. A brand-new version was released on 2026-11-16.

Main sections: statistics (cluster, user, VO and environmental footprint), catalogs (modules, tools, AI4Life models, LLMs),
tasks (try-me, persistent, batch and serverless deployments, snapshots), notifications, profile (credentials) and AI assistant.
Authenticated and anonymous views differ; functionalities unlock based on the user access level.

Each community gateway is a dedicated instance of the same application, customized with a color theme, links, a subset of the catalog
and VO-specific statistics.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/papi`: every operation (catalogs, deployments, stats, secrets, snapshots, LLM keys, assistant).
* :doc:`/components/core/keycloak`: authentication of users (one client per environment).
* :doc:`/components/core/nextcloud`: Nextcloud Login Flow to generate Rclone credentials.
* :doc:`/components/tools/llm-deployment`: HuggingFace OAuth flow to link the user account.
* :doc:`/components/mlops/driftwatch`: shows drift status of deployments; :doc:`/components/mlops/mlflow` credentials shown in the profile.
* :doc:`/components/modules/provenance`: embeds the provenance graph viewer in the module page.
* :doc:`/components/external/egi-infrastructure-manager`: one-click deployment of modules in external clouds.
* :doc:`/components/services/status`: reads downtime/maintenance notifications.
* :doc:`/components/services/plausible`: privacy-friendly usage analytics.

Used by
^^^^^^^

* End users (all user roles).
* :doc:`/components/mlops/driftwatch`: updates the dashboard with the drift status.

Deployment instructions
-----------------------

* Code: https://github.com/ai4os/ai4-dashboard
* Docker images built with GitHub Actions and published in :doc:`Harbor </components/core/harbor>`; releases with Release Please.
* Unit tests with Jest, end-to-end tests with Cypress, code quality with :doc:`SonarQube </components/services/sonarqube>`.
* Serving: nginx, behind the :doc:`HAProxy </components/services/haproxy>` reverse proxy.

Additional configuration
------------------------

* Each new domain must be registered in :doc:`/components/services/nsupdate-dns`, in HAProxy and in the Keycloak Dashboard client (see :doc:`/howtos/support-new-project`).
* Community customization: theme, links and catalog filters.
* Production and development use different Keycloak clients.
