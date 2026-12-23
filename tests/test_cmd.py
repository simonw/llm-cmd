from llm.plugins import pm


def test_plugin_is_installed():
    names = [mod.__name__ for mod in pm.get_plugins()]
    assert "llm_cmd" in names


def test_cmd_includes_stdin_in_prompt(monkeypatch):
    import llm
    import llm_cmd
    from click.testing import CliRunner
    from llm.cli import cli

    captured = {}

    class FakeModel:
        needs_key = None

        def prompt(self, prompt, system=None):
            captured["prompt"] = prompt
            return "echo hi"

    monkeypatch.setattr(llm, "get_model", lambda model_id: FakeModel())
    monkeypatch.setattr(llm_cmd, "interactive_exec", lambda command: None)
    result = CliRunner().invoke(cli, ["cmd", "explain"], input="some stdin")
    assert result.exit_code == 0
    assert "explain" in captured["prompt"]
    assert "some stdin" in captured["prompt"]
