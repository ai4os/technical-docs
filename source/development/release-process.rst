Release process
===============

Versioning
----------

Semantic versioning with Conventional Commits (``feat:``, ``fix:``, ``style:``; ``!`` for breaking changes). Release Please parses the history,
opens a release pull request and, when merged, creates the GitHub release and updates ``CHANGELOG.md``.

CI/CD pipelines
---------------

* PAPI and Dashboard: GitHub Actions build Docker images and push them to Harbor for the production and development branches; images are tagged with the commit hash for rollbacks.
* Modules: Jenkins (:doc:`/components/modules/cicd`).
* PAPI follows Continuous Delivery: the main branch is always deployable (manual deployment step).

Release checklist
-----------------

PAPI deployment: a VM at IFCA pulls the image and runs it with Docker Compose (secrets as environment variables, Nomad TLS certificates, accounting volume), behind HAProxy.

.. todo:: Document the release checklist of the Dashboard and the rollout order when PAPI and Dashboard releases are coupled.
