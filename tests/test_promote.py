from types import SimpleNamespace

from src import promote


class FakeMLflowClient:
    def __init__(self):
        self.promoted_aliases = []

    def get_model_version_by_alias(self, name, alias):
        assert name == "breast-cancer-classifier"
        assert alias == "staging"
        return SimpleNamespace(version=4)

    def set_registered_model_alias(self, name, alias, version):
        self.promoted_aliases.append({
            "name": name,
            "alias": alias,
            "version": version,
        })


def setup_promotion_test(monkeypatch, evaluation_result):
    client = FakeMLflowClient()
    evaluated_uris = []

    monkeypatch.setattr(
        promote.mlflow,
        "set_tracking_uri",
        lambda uri: None,
    )
    monkeypatch.setattr(
        promote.mlflow,
        "MlflowClient",
        lambda: client,
    )

    def fake_evaluate_model(model_uri):
        evaluated_uris.append(model_uri)
        return evaluation_result

    monkeypatch.setattr(
        promote,
        "evaluate_model",
        fake_evaluate_model,
    )

    return client, evaluated_uris



def test_failed_evaluation_blocks_production_promotion(monkeypatch, capsys):
    client, evaluated_uris = setup_promotion_test(
        monkeypatch,
        evaluation_result=False,
    )

    result = promote.promote_model()
    output = capsys.readouterr().out
    print(output)

    assert result is False
    assert "PROMOTION BLOCKED: Model evaluation failed." in output
    assert evaluated_uris == [
        "models:/breast-cancer-classifier/4"
    ]
    assert client.promoted_aliases == []

def test_successful_evaluation_promotes_exact_staging_version(monkeypatch):
    client, evaluated_uris = setup_promotion_test(
        monkeypatch,
        evaluation_result=True,
    )

    result = promote.promote_model()

    assert result is True
    assert evaluated_uris == [
        "models:/breast-cancer-classifier/4"
    ]
    assert client.promoted_aliases == [
        {
            "name": "breast-cancer-classifier",
            "alias": "production",
            "version": 4,
        }
    ]
