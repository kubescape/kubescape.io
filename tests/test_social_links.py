"""Unit tests for the website's social links."""
from pathlib import Path
import unittest

from mkdocs.utils import yaml_load

ROOT = Path(__file__).resolve().parents[1]
MKDOCS_YML = ROOT / 'mkdocs.yml'
HEADER_HTML = ROOT / 'overrides/partials/header.html'


SLACK_CHANNEL_URL = 'https://cloud-native.slack.com/archives/C04EY3ZF9GE'


class SocialLinksTest(unittest.TestCase):
    def test_footer_social_links_use_the_project_accounts_and_brands(self):
        with MKDOCS_YML.open(encoding='utf-8') as config:
            social = yaml_load(config)['extra']['social']
        self.assertIn({
            'icon': 'fontawesome/brands/slack',
            'link': SLACK_CHANNEL_URL,
            'name': 'Kubescape on CNCF Slack',
        }, social)
        self.assertIn({
            'icon': 'fontawesome/brands/linkedin',
            'link': 'https://www.linkedin.com/showcase/cncf-kubescape/about/',
            'name': 'Kubescape on LinkedIn',
        }, social)
        self.assertIn({
            'icon': 'fontawesome/brands/x-twitter',
            'link': 'https://x.com/kubescape',
            'name': 'Kubescape on X',
        }, social)
        self.assertNotIn('fontawesome/brands/twitter', [entry['icon'] for entry in social])

    def test_header_partial_includes_slack_button(self):
        header_text = HEADER_HTML.read_text(encoding='utf-8')
        self.assertIn(SLACK_CHANNEL_URL, header_text)
        self.assertIn('.icons/custom/slack.svg', header_text)
        self.assertIn('aria-label="Join Kubescape on CNCF Slack"', header_text)
        self.assertIn('class="md-header__button md-icon slack-link"', header_text)

    def test_custom_colorful_slack_svg_exists(self):
        svg_path = ROOT / 'overrides/.icons/custom/slack.svg'
        self.assertTrue(svg_path.exists())
        svg_text = svg_path.read_text(encoding='utf-8')
        for cls in ('slack-b', 'slack-g', 'slack-y', 'slack-r'):
            self.assertIn(cls, svg_text)


if __name__ == '__main__':
    unittest.main()
