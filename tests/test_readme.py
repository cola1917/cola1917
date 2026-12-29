import importlib.util
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
spec = importlib.util.spec_from_file_location('validator', ROOT / 'scripts/validate_profile.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ProfileCardTests(unittest.TestCase):
    def test_both_readmes_pass_static_validation(self):
        for name in ('README.md', 'README.zh-CN.md'):
            with self.subTest(name=name):
                validator.check_readme((ROOT / name).read_text(encoding='utf-8'), name)

    def test_unsafe_or_non_badge_images_rejected(self):
        base = (ROOT / 'README.md').read_text(encoding='utf-8')
        for bad in ['<img src="assets/banner-light.svg">',
                    '![x](https://example.com/track.png)',
                    '<script>alert(1)</script>',
                    '<!-- BEGIN AUTO:SELECTED_CONTRIBUTIONS -->']:
            with self.subTest(bad=bad):
                with self.assertRaises(AssertionError):
                    validator.check_readme(base + '\n' + bad, 'README.md')

    def test_missing_contact_or_job_status_rejected(self):
        base = (ROOT / 'README.md').read_text(encoding='utf-8')
        with self.assertRaises(AssertionError):
            validator.check_readme(base.replace('mailto:colawang1997@outlook.com', ''), 'README.md')
        with self.assertRaises(AssertionError):
            validator.check_readme(base.replace('looking for opportunities', ''), 'README.md')


if __name__ == '__main__':
    unittest.main()
