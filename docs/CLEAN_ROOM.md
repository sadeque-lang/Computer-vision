# Clean-room implementation protocol

## Purpose
The new implementation is authored independently. Earlier app archives and public projects may be consulted to understand user-visible requirements and general technical approaches, but their source code, models, datasets, calibration samples, and media assets are not copied.

## Rules
1. Work from this repository's written requirements and architecture.
2. Do not copy/paste, translate, port, or mechanically rewrite code from the earlier archives or public reference projects.
3. Do not include bundled executables, virtual environments, generated code, model weights, custom gesture data, or media from the old archives.
4. Choose third-party dependencies independently; record exact versions, licenses, origin, and notices before shipping.
5. Treat ML model weights and datasets as separate assets with their own license, provenance, checksum, and redistribution review.
6. Create original placeholder assets for development; only add user-supplied or appropriately licensed assets after rights are confirmed.
7. Keep an implementation log with design decisions and test evidence.

## Permitted technical research
Reading official documentation, API contracts, papers, model cards, and architecture descriptions is permitted. Implementations must be written independently and tested against our own interfaces.

## Release requirements
Every release must include a dependency inventory/SBOM and all required third-party notices. If an asset's origin or redistribution permission is unclear, it must not ship.
