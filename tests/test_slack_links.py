"""Unit tests for the Slack community links in header and footer."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MKDOCS_YML = ROOT / 'mkdocs.yml'
HEADER_HTML = ROOT / 'overrides/partials/header.html'
COMMUNITY_MD = ROOT / 'docs/project/community.md'


SLACK_CHANNEL_URL = 'https://cloud-native.slack.com/archives/C04EY3ZF9GE'


class SlackCommunityLinksTest(unittest.TestCase):
    def test_footer_social_config_includes_slack(self):
        config_text = MKDOCS_YML.read_text(encoding='utf-8')
        self.assertIn('fontawesome/brands/slack', config_text)
        self.assertIn(SLACK_CHANNEL_URL, config_text)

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

    def test_community_slack_anchor_exists(self):
        community_text = COMMUNITY_MD.read_text(encoding='utf-8')
        self.assertIn('## Slack', community_text)


if __name__ == '__main__':
    unittest.main()
