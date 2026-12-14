"""Deterministic validation rules for repository change plans."""

from collections.abc import Iterable


class ChangePolicy:
    """Validates planned repository changes before files are written."""

    def __init__(
        self,
        allowed_paths: Iterable[str] | None = None,
        protected_prefixes: Iterable[str] | None = None,
        max_files: int | None = None,
    ) -> None:
        self.allowed_paths = (
            set(allowed_paths)
            if allowed_paths is not None
            else None
        )

        self.protected_prefixes = tuple(
            protected_prefixes or ()
        )

        self.max_files = max_files

    def validate(
        self,
        plan: list[dict[str, str]],
    ) -> list[dict[str, str]]:
        """Validate and return the change plan."""

        if (
            self.max_files is not None
            and len(plan) > self.max_files
        ):
            raise ValueError(
                f"Change plan exceeds maximum allowed files: "
                f"{self.max_files}"
            )
        for change in plan:
            path = change.get("path")

            if not path:
                raise ValueError(
                    "Change path is required."
                )

            if (
                self.allowed_paths is not None
                and path not in self.allowed_paths
            ):
                raise ValueError(
                    f"Path is not allowed by change policy: {path}"
                )

            for prefix in self.protected_prefixes:
                if path.startswith(prefix):
                    raise ValueError(
                        f"Path is protected by change policy: {path}"
                    )

        return plan