"""
Content Organizer Agent - Sub-Agent for Presentation Content Organization

This agent transforms research data into presentation-ready content with
optimized structure, narrative flow, and visual planning.
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class ContentOrganizerAgent:
    """
    Content Organizer Agent that transforms research into presentation content.
    Works in collaboration with Research Agent and prepares content for Design and PPTX skills.
    """
    
    def __init__(self):
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.model = os.getenv("ORGANIZER_AGENT_MODEL", "claude-sonnet-4")
        self.max_tokens = int(os.getenv("MAX_TOKENS", "4096"))
        
        # Load system prompt
        prompt_path = os.path.join(os.path.dirname(__file__), "system_prompt.md")
        with open(prompt_path, 'r', encoding='utf-8') as f:
            self.system_prompt = f.read()
    
    def organize(
        self, 
        research_data: Dict[str, Any],
        num_slides: int = 10,
        style: str = "professional"
    ) -> Dict[str, Any]:
        """
        Organize research data into presentation content
        
        Args:
            research_data: Research data from Research Agent
            num_slides: Target number of slides
            style: Presentation style (minimalist, modern, professional, creative)
        
        Returns:
            Structured presentation content
        """
        # Build context for Claude
        context = self._build_organization_context(research_data, num_slides, style)
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=self.system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": context
                }
            ]
        )
        
        # Parse Claude's response
        response_text = message.content[0].text
        
        # Try to extract JSON from the response
        try:
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                json_str = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                json_str = response_text[json_start:json_end].strip()
            else:
                json_str = response_text
            
            presentation_data = json.loads(json_str)
        except json.JSONDecodeError as e:
            print(f"JSON parsing error: {e}")
            # Fallback: create basic structure
            presentation_data = self._create_fallback_structure(
                research_data, 
                num_slides, 
                style
            )
        
        # Save organized content
        output_dir = os.path.join(os.getenv("OUTPUT_DIR", "./output"), "design")
        os.makedirs(output_dir, exist_ok=True)
        
        topic = research_data.get("topic", "presentation")
        output_path = os.path.join(output_dir, f"{topic.replace(' ', '_')}_content.json")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(presentation_data, f, indent=2, ensure_ascii=False)
        
        print(f"Content organization completed. Results saved to: {output_path}")
        
        return presentation_data
    
    def _build_organization_context(
        self,
        research_data: Dict[str, Any],
        num_slides: int,
        style: str
    ) -> str:
        """Build context for Claude's content organization"""
        context = f"""Please organize the following research data into a compelling presentation.

TARGET SLIDES: {num_slides}
PRESENTATION STYLE: {style}

RESEARCH DATA:
{json.dumps(research_data, indent=2, ensure_ascii=False)}

Please create a presentation structure that:
1. Tells a compelling story with clear narrative flow
2. Distributes information appropriately across {num_slides} slides
3. Balances text, data, and visual elements
4. Matches the "{style}" aesthetic
5. Provides clear specifications for the Design and PPTX skills

Output your result in the JSON format specified in your system prompt.
Ensure each slide has appropriate content density and visual planning.
"""
        return context
    
    def _create_fallback_structure(
        self,
        research_data: Dict[str, Any],
        num_slides: int,
        style: str
    ) -> Dict[str, Any]:
        """Create a basic fallback structure if JSON parsing fails"""
        topic = research_data.get("topic", "Presentation")
        
        return {
            "presentation_metadata": {
                "title": topic,
                "subtitle": research_data.get("summary", "")[:100],
                "total_slides": num_slides,
                "theme_suggestion": style,
                "color_palette": ["#2c3e50", "#3498db", "#e74c3c"],
                "estimated_duration": f"{num_slides * 2} minutes"
            },
            "slides": [
                {
                    "slide_number": 1,
                    "slide_type": "title",
                    "layout": "title_only",
                    "title": topic,
                    "subtitle": research_data.get("summary", "")[:200],
                    "content": {},
                    "visual_elements": [],
                    "speaker_notes": "Introduction slide",
                    "design_hints": {
                        "emphasis_level": "high",
                        "visual_weight": "light",
                        "animation_suggestion": "fade-in"
                    }
                }
            ],
            "appendix": {
                "sources": research_data.get("key_points", []),
                "additional_data": []
            }
        }


if __name__ == "__main__":
    # Test the content organizer agent
    # Load sample research data
    sample_research = {
        "topic": "AI技術の最新トレンド",
        "research_date": datetime.now().isoformat(),
        "summary": "AI技術の最新動向についての包括的な調査",
        "key_points": [],
        "statistics": [],
        "notable_quotes": [],
        "visual_suggestions": []
    }
    
    agent = ContentOrganizerAgent()
    results = agent.organize(sample_research, num_slides=10, style="professional")
    print(json.dumps(results, indent=2, ensure_ascii=False))
