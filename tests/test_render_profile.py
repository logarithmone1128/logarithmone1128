import importlib.util
import pathlib
import unittest


MODULE_PATH = pathlib.Path(__file__).parents[1] / "tools" / "render_profile.py"
SPEC = importlib.util.spec_from_file_location("render_profile", MODULE_PATH)
render_profile = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(render_profile)


class RenderProfileTests(unittest.TestCase):
    def test_normalized_state(self):
        self.assertEqual(
            render_profile.normalized_state({"state": "open", "merged_at": None}),
            "under_review",
        )
        self.assertEqual(
            render_profile.normalized_state(
                {"state": "closed", "merged_at": "2026-08-14T12:00:00Z"}
            ),
            "merged",
        )
        self.assertEqual(
            render_profile.normalized_state({"state": "closed", "merged_at": None}),
            "closed",
        )

    def test_replace_section_preserves_surrounding_content(self):
        source = "before\n<!-- contributions:start -->\nold\n<!-- contributions:end -->\nafter\n"
        result = render_profile.replace_section(source, "new")
        self.assertEqual(
            result,
            "before\n<!-- contributions:start -->\nnew\n<!-- contributions:end -->\nafter\n",
        )


if __name__ == "__main__":
    unittest.main()
