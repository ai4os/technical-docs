AI4EOSC technical documentation
===============================

Technical documentation of the AI4EOSC platform, aimed at platform developers and operators: how the components are built, where they run,
how they relate to each other and how to deploy, configure and maintain them.
For usage instructions, see the `user documentation <https://docs.ai4eosc.eu>`__.


.. grid:: 2
    :gutter: 3

    .. grid-item-card:: Architecture
        :link: /architecture/index
        :link-type: doc

        High-level view of the platform, its components and their interactions.

    .. grid-item-card:: Components
        :link: /components/index
        :link-type: doc

        Technical description of each platform component.

    .. grid-item-card:: Infrastructure and deployment
        :link: /infrastructure/index
        :link-type: doc

        How the platform is deployed, configured and extended.

    .. grid-item-card:: Operations
        :link: /operations/index
        :link-type: doc

        Monitoring, maintenance and troubleshooting.

    .. grid-item-card:: Development
        :link: /development/index
        :link-type: doc

        Contributing to the platform: environments, testing and releases.

    .. grid-item-card:: Reference
        :link: /reference/index
        :link-type: doc

        Configuration, APIs, repositories and glossary.


.. toctree::
   :maxdepth: 2
   :caption: Architecture
   :hidden:

   architecture/index
   architecture/overview
   architecture/gateways
   architecture/authentication
   architecture/data-flows
   architecture/security

.. toctree::
   :maxdepth: 2
   :caption: HowTos
   :hidden:

   howtos/self-deploy
   howtos/support-new-project
   howtos/organize-tutorial

.. toctree::
   :maxdepth: 1
   :caption: Components
   :hidden:

   components/index

.. toctree::
   :titlesonly:
   :caption: Core components
   :hidden:

   components/core/dashboard
   components/core/papi
   components/core/keycloak
   components/core/vault
   components/core/nextcloud
   components/core/harbor

.. toctree::
   :titlesonly:
   :caption: Infrastructure components
   :hidden:

   components/infrastructure/nomad
   components/infrastructure/nomad-tests
   components/infrastructure/accounting
   components/infrastructure/sidecar-tasks
   components/infrastructure/oscar
   components/infrastructure/ai4compose
   components/infrastructure/paas-orchestration
   components/infrastructure/indigo-iam

.. toctree::
   :titlesonly:
   :caption: AI module components
   :hidden:

   components/modules/module-catalog
   components/modules/module-templates
   components/modules/deepaas
   components/modules/deepaas-ui
   components/modules/ai4-metadata
   components/modules/provenance
   components/modules/cicd

.. toctree::
   :titlesonly:
   :caption: Tools and MLOps
   :hidden:

   components/tools/tools-catalog
   components/tools/dev-env
   components/tools/cvat
   components/tools/federated-learning
   components/tools/llm-deployment
   components/tools/ai4life-connector
   components/mlops/mlflow
   components/mlops/driftwatch

.. toctree::
   :titlesonly:
   :caption: Generative AI components
   :hidden:

   components/genai/llm-gateway
   components/genai/genai-chat
   components/genai/ai-assistant
   components/genai/milvus

.. toctree::
   :titlesonly:
   :caption: Cross-cutting services
   :hidden:

   components/services/documentation
   components/services/helpdesk
   components/services/community
   components/services/status
   components/services/plausible
   components/services/sonarqube
   components/services/nsupdate-dns
   components/services/haproxy
   components/services/argocd
   components/services/grafana
   components/services/wattnet-greendigit

.. toctree::
   :titlesonly:
   :caption: External services
   :hidden:

   components/external/identity-providers
   components/external/zenodo
   components/external/dockerhub
   components/external/egi-infrastructure-manager
   components/external/eosc-eu-node

.. toctree::
   :maxdepth: 2
   :caption: Infrastructure and deployment
   :hidden:

   infrastructure/index
   infrastructure/datacenters
   infrastructure/networking
   infrastructure/storage-providers

.. toctree::
   :maxdepth: 2
   :caption: Operations
   :hidden:

   operations/index
   operations/monitoring
   operations/backup-recovery
   operations/upgrades
   operations/troubleshooting

.. toctree::
   :maxdepth: 2
   :caption: Development
   :hidden:

   development/index
   development/environment
   development/testing
   development/release-process
   development/contributing

.. toctree::
   :maxdepth: 2
   :caption: Reference
   :hidden:

   reference/index
   reference/configuration
   reference/repositories
   reference/glossary
