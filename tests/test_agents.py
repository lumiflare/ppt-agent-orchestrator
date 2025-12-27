"""
Test Suite for PPT Agent Orchestrator
"""

import unittest
import sys
import os
import json

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.research_agent.agent import ResearchAgent
from agents.content_organizer_agent.agent import ContentOrganizerAgent
from skills.design_skill.design import DesignSkill
from skills.pptx_skill.pptx_generator import PPTXSkill


class TestResearchAgent(unittest.TestCase):
    """Test Research Agent functionality"""
    
    def setUp(self):
        self.agent = ResearchAgent()
    
    def test_initialization(self):
        """Test agent initializes correctly"""
        self.assertIsNotNone(self.agent)
        self.assertIsNotNone(self.agent.client)
        self.assertIsNotNone(self.agent.system_prompt)
    
    def test_mock_search(self):
        """Test mock search results"""
        results = self.agent._mock_search_results("test query")
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)


class TestContentOrganizerAgent(unittest.TestCase):
    """Test Content Organizer Agent functionality"""
    
    def setUp(self):
        self.agent = ContentOrganizerAgent()
    
    def test_initialization(self):
        """Test agent initializes correctly"""
        self.assertIsNotNone(self.agent)
        self.assertIsNotNone(self.agent.client)
        self.assertIsNotNone(self.agent.system_prompt)
    
    def test_fallback_structure(self):
        """Test fallback structure creation"""
        research_data = {
            "topic": "Test Topic",
            "summary": "Test summary",
            "key_points": []
        }
        
        structure = self.agent._create_fallback_structure(
            research_data,
            num_slides=5,
            style="professional"
        )
        
        self.assertIn("presentation_metadata", structure)
        self.assertIn("slides", structure)
        self.assertEqual(len(structure["slides"]), 1)  # At least title slide


class TestDesignSkill(unittest.TestCase):
    """Test Design Skill functionality"""
    
    def setUp(self):
        self.skill = DesignSkill()
    
    def test_initialization(self):
        """Test skill initializes correctly"""
        self.assertIsNotNone(self.skill)
        self.assertIsNotNone(self.skill.client)
        self.assertIsNotNone(self.skill.skill_prompt)
    
    def test_html_extraction(self):
        """Test HTML extraction from response"""
        sample_response = """
Here's the HTML:
```html
<!DOCTYPE html>
<html>
<body>Test</body>
</html>
```
        """
        
        html = self.skill._extract_html(sample_response)
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("<html>", html)


class TestPPTXSkill(unittest.TestCase):
    """Test PPTX Skill functionality"""
    
    def setUp(self):
        self.skill = PPTXSkill()
    
    def test_initialization(self):
        """Test skill initializes correctly"""
        self.assertIsNotNone(self.skill)
    
    def test_color_parsing(self):
        """Test color parsing"""
        color = self.skill._parse_color("#FF5733")
        self.assertEqual(color.r, 255)
        self.assertEqual(color.g, 87)
        self.assertEqual(color.b, 51)


if __name__ == '__main__':
    print("Running PPT Agent Orchestrator Tests...")
    unittest.main()
