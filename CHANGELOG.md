# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

This file is maintained by release-please from Conventional-Commit PR titles; do not edit it by hand.
Entries before the release-please adoption were written manually.

## [0.12.10](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/compare/v0.12.9...v0.12.10) (2026-12-22)


### Documentation

* hand off HTTP-layer maintenance to grow-the-music-tree-api ([#82](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/issues/82)) ([e820536](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/commit/e820536c67bf14c828b22b93af51b7770e0b7e5b))

## [0.12.9](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/compare/v0.12.8...v0.12.9) (2026-12-01)


### Bug Fixes

* format edge-case validation errors ([#72](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/issues/72)) ([bcccac6](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/commit/bcccac673a4ddd410d92d4b291419c68fe409cde))

## [0.12.8](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/compare/v0.12.7...v0.12.8) (2026-12-01)


### Bug Fixes

* return a 400 validation error for Django ValidationError ([#70](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/issues/70)) ([83c013b](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/commit/83c013b207915d7f95de8102ff40a9ad4d5d7edb))

## [0.12.7](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/compare/v0.12.6...v0.12.7) (2026-12-01)


### Bug Fixes

* catch Django FieldDoesNotExist in get_related_model ([#68](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/issues/68)) ([1b08279](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/commit/1b08279dc7d74fe867eef55688c417521339ebc8))

## [0.12.6](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/compare/v0.12.5...v0.12.6) (2026-11-26)


### Documentation

* point the README CI badge at validate.yml ([#59](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/issues/59)) ([a02c9c9](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/commit/a02c9c90375fc8cbf138dcbc3ccf3c7795bcba53))

## [0.12.5](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/compare/v0.12.4...v0.12.5) (2026-11-25)


### Bug Fixes

* **filtering:** keep RelatedObjectCharFilter from repeating rows on many-to-many ([#55](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/issues/55)) ([daf60ff](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/commit/daf60ff3f2771a10c1354bfb8869ea0ee2b3dc56))

## [0.12.4](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/compare/v0.12.3...v0.12.4) (2026-11-25)


### Bug Fixes

* **pagination:** reject invalid page_size with 400 ([#53](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/issues/53)) ([ebff0eb](https://github.com/BehindTheMusicTree/the-music-tree-api-kit/commit/ebff0eb45709ccc50c49c25b1a6f815ac35c6eab))

## [0.12.3] - 2026-11-15

### Fixed

- Detail lookups now honor queryset visibility and object permissions in one query. Private resources remain owner-scoped; collection query filters do not affect detail lookup. `get_detail_queryset()` allows explicit detail filtering.

## [0.12.2] - 2026-11-12

### Fixed

- 401 responses for `NotAuthenticated` / `AuthenticationFailed` now carry a `WWW-Authenticate` header taken from the exception's `auth_header` (RFC 6750): `AuthenticationFailed` on a `Bearer` challenge adds `error="invalid_token", error_description="<code>"` (other schemes are untouched), `NotAuthenticated` sends the bare challenge, and no header is sent without an `auth_header`. The JSON body is unchanged. Covered by `tests/test_error_response.py`.

## [0.12.1] - 2026-11-12

### Fixed

- `AppListField` no longer turns every non-empty list into `None`. `AppField.to_internal_value`, a silent sink returning `None`, shadowed the concrete DRF field in the MRO and is removed, so `super().to_internal_value` reaches the real field. A child's `AppValidationException` is now re-raised under the list field's name with the child's code (`AppListField.run_child_validation`) instead of being wrapped by DRF in an `{index: ...}` dict. Covered by `tests/test_serializer_fields.py`.

### CI

- Pin the shared release workflows to the lag-tolerant github-workflows commit 79c1362, so tag creation tolerates GitHub read-after-write delays.

## [0.12.0] - 2026-11-11

### Added

- `commons_image` package: the Wikimedia Commons image pieces that grow's `Artist` had inline, made reusable. The abstract `CommonsImage` model (five `image_*` columns), `commons_image_complete_constraint(name)` (concrete models add it to their own `Meta`, since a subclass `Meta` does not inherit it), `validate_commons_image` (pure validator returning the first error message), `CommonsImageSerializer` (nested input field, JSON only; a plain DRF serializer so errors are reported under the parent's `image` field; accepts `null` when `allow_null`), and `commons_image_kwargs` / `commons_image_representation` to map an image object to and from the columns. Covered by `tests/test_commons_image.py`.

### Changed

- Automate release tags after version changes merge to main.

- Share project agent guidance across Claude and Codex, with CI checking for drift.

### Fixed

- `AppInputSerializer` duplicate-field detection is per JSON object: a nested object reusing a parent field's name (`{"url": …, "image": {"url": …}}`) is no longer reported as a duplicate. Covered by `tests/test_serializer_fields.py`.

- Restored the canonical Apache 2.0 license text: a sentence in the "Work" definition had been altered, so GitHub did not recognize the license.

## [0.11.0] - 2026-10-27

### Fixed

- A plain `save()` on an existing `PublicStandardResource` descendant now persists every changed field. It used to write only `updated_on`, because `BaseModel.save()` narrowed `update_fields` to the fields registered through `add_modified_field`. A partial `save(update_fields=[...])` still writes only the listed fields plus `updated_on`, and no longer mutates the caller's list. Covered by `tests/test_fixture_models.py`.

### Removed

- **BREAKING —** `ensure_update_field` / `ensure_update_fields` (the `BaseModel` static methods and the `save_context` functions). They narrowed a plain save the same way and had no callers.

## [0.10.4] - 2026-10-15

### Fixed

- `AppFilterSet` compares request params in snake_case, so a camelCase pagination/non-filter param (`pageSize`, `withTotal`) matches its declared snake_case name whether or not `CamelToSnakeMiddleware` ran. `pageSize` is no longer a separate allowed entry; `ConsistentParametersFilterBackend` shares the same `PAGINATION_PARAMS` constant. Covered by `tests/test_filterset_non_filter_params.py`.

## [0.10.3] - 2026-10-15

### Changed

- `Django` and `djangorestframework` are now ranges (`>=5.2.8,<5.3`, `>=3.15.1,<4`) instead of exact pins, so consumers can take security patches without a kit release.

## [0.10.2] - 2026-10-14

### Fixed

- `ErrorResponse` / `custom_exception_handler` map DRF `NotFound` to 404 `not_found` through the existing `Http404` path, keeping its detail message, instead of a 500 `internal_error`. Any other DRF `APIException` without a dedicated handler (e.g. `Throttled`, `NotAcceptable`, custom subclasses) now keeps its own `status_code` and `default_code` instead of collapsing into a 500; this fallback runs after the handler registry, so handlers consumers register for their own `APIException` subclasses still win. Exceptions that already had handlers are unchanged. Covered by tests.

## [0.10.1] - 2026-10-13

### Fixed

- `ForeignKeyFilter` reports invalid-UUID errors under the public query param (`field_name_public`, e.g. `parent`) instead of the internal ORM path, restoring hear's pre-move error contract. Covered by a test.

## [0.10.0] - 2026-10-13

### Added

- `filtering.filter.char` (`EmptiableCharFilter`, `NonEmptiableCharFilter`, `EnumCharFilter`, `OptionalEnumCharFilter`, `RelatedObjectCharFilter`), `filtering.filter.foreign_key` (`ForeignKeyFilter`, `NonSelfReferencingFilter`, `DescendantAwareFilter`) and `filtering.set.private_unique_resource` (`PrivateUniqueResourceFilterSet` + `Fields`), moved from the grow/hear APIs so both share one copy. Covered by tests.

## [0.9.1] - 2026-10-02

### Fixed

- `AppModelViewSet` list querysets now append `pk` to the manager's default ordering. Default orderings such as `created_on` aren't unique, so OFFSET pagination over tied rows could repeat or skip items between pages. Covered by tests.

## [0.9.0] - 2026-09-30

### Added

- Added `StrictBooleanFilter` (`filtering/filter/StrictBooleanFilter.py`), a `BooleanFilter` whose field accepts only `true`, `false`, `1`, `0` or an empty value (case-insensitive) and rejects anything else, instead of silently ignoring it as django-filter's `NullBooleanField` does. Covered by tests.

### Changed

- `ConsistentParametersFilterBackend` now turns an invalid filterset form (e.g. `?isUnacceptedRoot=yes` on a `StrictBooleanFilter`) into a 400 `invalid_filter` error, or `invalid_filters` when several filters are invalid, in the same shape as the unknown-filter error, instead of django-filter's generic `invalid` validation error.

## [0.8.0] - 2026-09-27

### Added

- Added `EagerLoadingMixin`. A serializer that mixes it in declares, in `setup_queryset(queryset, prefix="")`, the joins, prefetches and annotations its own fields read. A parent serializer composes the needs of nested serializers under a relation-path `prefix`. `AppModelViewSet` applies the list serializer's needs in `_get_paginated_list_response` and the detailed serializer's needs on retrieve, create and update responses (re-reading the instance through `setup_queryset`), so nested fields stop costing one query per row. Serializers that don't mix it in behave exactly as before. Covered by list, retrieve and detailed-response query-count tests.

## [0.7.0] - 2026-09-25

### Added

- Added `AppModelViewSet.get_owner(request)`, resolved once per request into `request.owner`: the user whose private rows the request reads and writes. It defaults to `request.user`; override it to return `None` so a resource is scoped to ownerless, shared rows (`user IS NULL`) whatever the caller. The viewset's queryset, `get_object`, user injection on writes, and `PrivateUuidField` now all go through `get_request_owner(request)`. Covered by tests.

## [0.6.0] - 2026-09-24

### Added

- Added `AppModelViewSet._get_manager_write_kwargs(request)`, an overridable hook (default `{}`) spread into every `create`/`update_instance`/`delete_instance` manager call, so subclasses can thread request-derived context (e.g. an acting-admin identifier) down to a manager without every manager needing to accept it.
- Local knowledge-graph tooling (`graphify`) wired up for Claude Code: `CLAUDE.md` section and
  `.claude/settings.json` PreToolUse hooks so Claude queries the graph before raw file searches.
  Graph output (`graphify-out/`) is gitignored, dev-only.

### Changed

- Renamed the `test.yml` GitHub Actions workflow to `validate.yml`.
- Configured the validation workflow to run on pushes to `main` and `develop`, in addition to pull requests targeting these branches.

## [0.5.0] - 2026-08-28

### Added

- `add_loopback_hosts`, a shared helper appending the loopback hosts (`127.0.0.1`,
  `127.0.0.1:<port>`, `localhost`, `localhost:<port>`) that Docker/Coolify healthchecks hit
  from inside the container, to `ALLOWED_HOSTS`. Both `hear-the-music-tree-api` and
  `grow-the-music-tree-api` need these regardless of their externally exposed hosts, since
  two independent healthcheck mechanisms (the Dockerfile's own `HEALTHCHECK` and Coolify's
  built-in container healthcheck) hit different loopback hosts and neither is configurable.

## [0.4.0] - 2026-08-25

### Added

- `CamelToSnakeMiddleware`, hoisted from `hear-the-music-tree-api`, plus a
  `djangorestframework-camel-case` dependency, so both `hear-the-music-tree-api` and
  `grow-the-music-tree-api` can share one camelCase JSON contract instead of only `hear`
  having it. `grow-the-music-tree-api` previously rendered snake_case JSON with no
  conversion layer at all, which diverged from `@behindthemusictree/app-kit`'s Zod schemas
  (written to the camelCase contract) and caused schema validation failures on every
  genre-playlist response.

## [0.3.0] - 2026-08-24

### Added

- `HostValidationMiddleware`, hoisted from `hear-the-music-tree-api`, fixing a bug where the
  middleware manually re-checked the full `host:port` string against `ALLOWED_HOSTS` after
  Django's own `HttpRequest.get_host()` already checked it (correctly, with the port stripped).
  That redundant check required every `ALLOWED_HOSTS` entry to be duplicated with and without its
  port to satisfy both checks; the shared version relies solely on `get_host()`.

## [0.2.0] - 2026-08-20

### Added

- `TrackablePlayCount` abstract model, hoisted from the identical implementations in `grow-the-music-tree-api` and `hear-the-music-tree-api`.

## [0.1.0] - 2026-08-11

- Initial release.
