Development environment
=======================

Local setup
-----------

* Components are Python packages (PAPI, metadata, DEEPaaS) or containerized web apps (Dashboard); each repository provides its own setup (PAPI: ``Makefile``, ``.vscode`` folder).
* Use the development instances: ``api.dev.ai4eosc.eu`` and ``dashboard.dev.ai4eosc.eu`` with their own Keycloak clients.
* A model development workspace is provided by the :doc:`/components/tools/dev-env`.

Tooling shared by the repositories
----------------------------------

* Ruff (lint/format) via pre-commit hooks; Pre-commit CI on pull requests.
* Conventional Commits and Release Please.
* SonarQube analysis.

See :doc:`/development/contributing` and :doc:`/development/release-process`.
