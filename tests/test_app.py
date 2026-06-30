import sys
from dataclasses import dataclass
from typing import Any


class FakeSessionState(dict):
    def __getattr__(self, key: str) -> Any:
        return self[key]

    def __setattr__(self, key: str, value: Any) -> None:
        self[key] = value


class FakeSidebar:
    def toggle(self, *_args: Any, **_kwargs: Any) -> bool:
        return False

    def button(self, *_args: Any, **_kwargs: Any) -> bool:
        return False

    def selectbox(self, _label: str, options: list[str], **_kwargs: Any) -> str:
        return options[0]

    def radio(self, *_args: Any, **_kwargs: Any) -> str:
        return "Upload Paper"

    def markdown(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def caption(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def subheader(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def warning(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def error(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def info(self, *_args: Any, **_kwargs: Any) -> None:
        return None


class FakeStreamlit:
    def __init__(self) -> None:
        self.sidebar = FakeSidebar()
        self.session_state = FakeSessionState()

    def set_page_config(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def rerun(self) -> None:
        raise AssertionError("rerun should not be called in this test")


@dataclass(frozen=True)
class FakeOllamaStatus:
    is_running: bool = True
    installed_models: list[str] | None = None
    selected_model: str = "qwen2.5:3b"
    warning: str = ""
    error: str = ""

    def __post_init__(self) -> None:
        if self.installed_models is None:
            object.__setattr__(self, "installed_models", ["qwen2.5:3b"])

    @property
    def has_models(self) -> bool:
        return bool(self.installed_models)


def test_app_imports_without_starting_runtime(monkeypatch, tmp_path):
    """Importing app must not start Streamlit work, Ollama discovery, or app DB setup."""

    monkeypatch.chdir(tmp_path)
    sys.modules.pop("app", None)

    def fail_if_called(*_args, **_kwargs):
        raise AssertionError("Ollama discovery must not run during app import")

    monkeypatch.setattr("ai.ollama_manager.ollama.Client", fail_if_called)

    import app

    assert callable(app.main)
    assert not (tmp_path / "paperlens.db").exists()
    assert not (tmp_path / "uploads").exists()


def test_app_main_renders_upload_route_with_mocked_runtime(monkeypatch):
    """The Streamlit entry point should wire dependencies without external services."""

    import app

    calls: list[tuple[Any, ...]] = []
    fake_db = object()
    fake_status = FakeOllamaStatus()

    monkeypatch.setattr(app, "st", FakeStreamlit())
    monkeypatch.setattr(
        app, "inject_global_styles", lambda theme_name: calls.append(("theme", theme_name))
    )
    monkeypatch.setattr(app, "get_ollama_status", lambda: fake_status)
    monkeypatch.setattr(app, "get_database", lambda: fake_db)
    monkeypatch.setattr(
        app,
        "render_upload_section",
        lambda db, model_name, ollama_status: calls.append((db, model_name, ollama_status)),
    )
    monkeypatch.setattr(
        app,
        "render_search_section",
        lambda _db: calls.append(("search",)),
    )

    app.main()

    assert ("theme", "Dark") in calls
    assert (fake_db, "qwen2.5:3b", fake_status) in calls
    assert ("search",) not in calls
