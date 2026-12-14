from agent.core.agent import Agent


def test_agent_builds_default_change_policy():
    policy = Agent._build_change_policy(
        {}
    )

    assert policy.allowed_paths is None
    assert policy.max_files == 2


def test_agent_builds_restricted_change_policy():
    policy = Agent._build_change_policy(
        {
            "allowed_paths": [
                "agent/utils/live_validation.py",
            ],
            "max_files": 1,
        }
    )

    assert policy.allowed_paths == {
        "agent/utils/live_validation.py",
    }

    assert policy.max_files == 1