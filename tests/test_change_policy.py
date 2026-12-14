import pytest

from agent.core.change_policy import ChangePolicy


def test_change_policy_allows_valid_plan():
    policy = ChangePolicy(
        allowed_paths={
            "agent/utils/live_validation.py",
        },
        max_files=1,
    )

    plan = [
        {
            "path": "agent/utils/live_validation.py",
            "action": "create",
            "reason": "Add validation function",
        }
    ]

    result = policy.validate(plan)

    assert result == plan


def test_change_policy_rejects_disallowed_path():
    policy = ChangePolicy(
        allowed_paths={
            "agent/utils/live_validation.py",
        },
    )

    plan = [
        {
            "path": "README.md",
            "action": "modify",
            "reason": "Unexpected documentation change",
        }
    ]

    with pytest.raises(
        ValueError,
        match="Path is not allowed",
    ):
        policy.validate(plan)


def test_change_policy_rejects_protected_prefix():
    policy = ChangePolicy(
        protected_prefixes={
            "tests/",
            "plugins/",
        },
    )

    plan = [
        {
            "path": "tests/test_example.py",
            "action": "modify",
            "reason": "Unexpected test change",
        }
    ]

    with pytest.raises(
        ValueError,
        match="Path is protected",
    ):
        policy.validate(plan)


def test_change_policy_rejects_too_many_files():
    policy = ChangePolicy(
        max_files=1,
    )

    plan = [
        {
            "path": "agent/a.py",
            "action": "create",
            "reason": "First file",
        },
        {
            "path": "agent/b.py",
            "action": "create",
            "reason": "Second file",
        },
    ]

    with pytest.raises(
        ValueError,
        match="exceeds maximum allowed files",
    ):
        policy.validate(plan)