Storage (Nextcloud)
===================

Current endpoint(s)
-------------------

* UI: https://share.cloud.ai4eosc.eu (monitored by Upptime)
* WebDAV: https://share.cloud.ai4eosc.eu/remote.php/webdav (and ``/remote.php/dav/files``)

Description
-----------

Platform-owned Nextcloud used to store user datasets and platform assets. Total capacity of 50 TB and a default extensible quota of 500 GB per user.
Accounts need manual validation by admins on first access.

The ``ai4os-storage`` subfolder of each workspace is used for: external datasets downloaded by DOI, CVAT backups, batch training logs and
drift detection samples.

Any other Rclone-compatible storage (Nextcloud, S3, ownCloud, Dropbox, Google Drive, Onedata, dCache, ...) can be connected instead.

Relations to other components
-----------------------------

Depends on
^^^^^^^^^^

* :doc:`/components/core/keycloak`: user authentication.

Used by
^^^^^^^

* :doc:`/components/core/dashboard`: Nextcloud Login Flow generates the Rclone credentials stored in :doc:`Vault </components/core/vault>`.
* :doc:`/components/core/papi`: reads credentials from Vault, lists/removes files, injects the mount configuration into Nomad jobs.
* :doc:`/components/infrastructure/sidecar-tasks`: the storage sidecar mounts the workspace under ``/storage`` with Rclone; the Zenodo sidecar writes datasets into it.
* :doc:`/components/tools/cvat`: periodic annotation backups.
* :doc:`/components/mlops/driftwatch`: stores the drift samples.

Deployment instructions
-----------------------

* Upstream documentation: https://docs.nextcloud.com
* Rclone: https://rclone.org/docs/
* .. todo:: Link the internal deployment instructions.

Additional configuration
------------------------

* Custom Nextcloud instances linked to the Dashboard must allow cross-origin requests (``PROPFIND``) from the Dashboard domains.
  See :doc:`/infrastructure/storage-providers` for the Apache configuration.
* Known limitation: network-mounted storage penalizes workloads with millions of small files.
