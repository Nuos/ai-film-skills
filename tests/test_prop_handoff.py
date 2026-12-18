"""Entry-point reachability only. Scene decisions need separate task review."""
import unittest
from pathlib import Path

class PropHandoff(unittest.TestCase):
    def test_required_decisions_visible_before_handoff(self):
        for skill, terms in {
            'director-agent': ('working end', 'critical_retention', 'audio only', 'original'),
            'ai-storyboard-director': ('换手', '复位', '工作端', '图槽'),
            'prop-asset': ('可见面', '补拍', '编写参考', '实际附件', '图槽'),
        }.items():
            with self.subTest(skill=skill):
                text = (Path(__file__).resolve().parents[1] / 'skills' / skill / 'SKILL.md').read_text()
                self.assertEqual([term for term in terms if term not in text], [])
