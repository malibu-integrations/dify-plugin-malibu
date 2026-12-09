from pathlib import Path
import unittest

import yaml

from provider.malibu import validate_malibu_credentials

ROOT = Path(__file__).resolve().parent.parent


class TestDifyMalibuPlugin(unittest.TestCase):
    def test_manifest_and_provider_yaml(self) -> None:
        manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "malibu")
        self.assertEqual(manifest["type"], "plugin")
        self.assertTrue((ROOT / "_assets" / manifest["icon"]).is_file())

        provider = yaml.safe_load((ROOT / "provider" / "malibu.yaml").read_text(encoding="utf-8"))
        self.assertEqual(provider["provider"], "malibu")
        self.assertEqual(
            provider["help"]["url"]["en_US"],
            "https://malibu.tech/console/keys/?ref=ghdify",
        )

    def test_predefined_models_match_position(self) -> None:
        positions = yaml.safe_load((ROOT / "models" / "llm" / "_position.yaml").read_text(encoding="utf-8"))
        yaml_models = []
        for path in sorted((ROOT / "models" / "llm").glob("*.yaml")):
            if path.name.startswith("_"):
                continue
            doc = yaml.safe_load(path.read_text(encoding="utf-8"))
            yaml_models.append(doc["model"])
            self.assertEqual(doc["model_type"], "llm")
        self.assertEqual(sorted(positions), sorted(yaml_models))

    def test_missing_api_key_raises(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            validate_malibu_credentials({})
        self.assertIn("ref=ghdify", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
