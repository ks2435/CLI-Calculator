from calculator import main as main_module

def test_main_calls_run_repl(monkeypatch):
    called = {"ok": False}

    def fake_run_repl(*args, **kwargs):
        called["ok"] = True

    monkeypatch.setattr(main_module, "run_repl", fake_run_repl)

    main_module.main()
    assert called["ok"] is True
