from src.providers import ProviderNotFoundError, available_providers, get_provider


def test_available_providers_contains_deepseek() -> None:
    assert "deepseek" in available_providers()


def test_get_provider_returns_deepseek_provider() -> None:
    provider = get_provider("deepseek")
    translated = provider.translate_text("Hello world", model="gpt-test")

    assert translated.startswith("[deepseek translation")
    assert "Hello world" in translated
    assert "model=gpt-test" in translated


def test_get_provider_unknown_raises() -> None:
    try:
        get_provider("unknown-provider")
        assert False, "Expected ProviderNotFoundError"
    except ProviderNotFoundError as exc:
        assert "Provider 'unknown-provider' is not supported" in str(exc)
