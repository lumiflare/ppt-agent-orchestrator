"""
Design Skill - Frontend Design for Presentations

Based on Anthropic's official frontend-design skill.
Creates distinctive, production-grade presentation designs using HTML/CSS/Tailwind.
"""

import json
import os
from typing import Dict, List, Any
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class DesignSkill:
    """
    Design Skill for creating presentation designs using frontend-design principles.
    Generates HTML/CSS designs with 16:9 aspect ratio for presentations.
    """
    
    def __init__(self):
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.model = "claude-sonnet-4"
        self.max_tokens = 8000  # More tokens for HTML generation
        
        # Load skill prompt
        skill_path = os.path.join(os.path.dirname(__file__), "SKILL.md")
        with open(skill_path, 'r', encoding='utf-8') as f:
            self.skill_prompt = f.read()
    
    def design(
        self,
        presentation_data: Dict[str, Any],
        style: str = "professional"
    ) -> str:
        """
        Create HTML/CSS design for presentation slides
        
        Args:
            presentation_data: Structured presentation content
            style: Design style (minimalist, modern, professional, creative)
        
        Returns:
            Path to generated HTML file
        """
        # Build design context
        context = self._build_design_context(presentation_data, style)
        
        # Combine skill prompt with context
        system_prompt = f"{self.skill_prompt}\n\n## Presentation-Specific Guidelines\n\n"
        system_prompt += "You are creating a presentation design with the following requirements:\n"
        system_prompt += "- Aspect ratio: 16:9 (1920x1080px)\n"
        system_prompt += "- Each slide should be a full-screen section\n"
        system_prompt += "- Use Tailwind CSS for styling\n"
        system_prompt += "- Create smooth transitions between slides\n"
        system_prompt += "- Ensure text is readable and properly sized for presentations\n"
        system_prompt += f"- Style aesthetic: {style}\n"
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": context
                }
            ]
        )
        
        # Extract HTML from response
        response_text = message.content[0].text
        html_content = self._extract_html(response_text)
        
        # Save HTML design
        output_dir = os.path.join(os.getenv("OUTPUT_DIR", "./output"), "design")
        os.makedirs(output_dir, exist_ok=True)
        
        topic = presentation_data.get("presentation_metadata", {}).get("title", "presentation")
        output_path = os.path.join(output_dir, f"{topic.replace(' ', '_')}_design.html")
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"Design created. HTML saved to: {output_path}")
        
        return output_path
    
    def _build_design_context(
        self,
        presentation_data: Dict[str, Any],
        style: str
    ) -> str:
        """Build context for design generation"""
        metadata = presentation_data.get("presentation_metadata", {})
        slides = presentation_data.get("slides", [])
        
        context = f"""Create a stunning, distinctive presentation design with the following content:

PRESENTATION TITLE: {metadata.get("title", "Untitled Presentation")}
SUBTITLE: {metadata.get("subtitle", "")}
TOTAL SLIDES: {metadata.get("total_slides", len(slides))}
STYLE: {style}
COLOR PALETTE: {", ".join(metadata.get("color_palette", ["#2c3e50", "#3498db", "#e74c3c"]))}

SLIDES:
"""
        for slide in slides:
            context += f"\n--- Slide {slide.get('slide_number', 0)} ({slide.get('slide_type', 'content')}) ---\n"
            context += f"Title: {slide.get('title', '')}\n"
            if slide.get('subtitle'):
                context += f"Subtitle: {slide.get('subtitle')}\n"
            
            content = slide.get('content', {})
            if content.get('main_points'):
                context += f"Main Points:\n"
                for point in content.get('main_points', []):
                    context += f"  • {point}\n"
            
            if content.get('statistics'):
                context += f"Statistics:\n"
                for stat in content.get('statistics', []):
                    context += f"  • {stat.get('label')}: {stat.get('value')}\n"
            
            if content.get('quotes'):
                for quote in content.get('quotes', []):
                    context += f"Quote: \"{quote.get('text')}\" - {quote.get('attribution')}\n"
        
        context += """

Please create a complete HTML file with:
1. Tailwind CSS from CDN
2. Each slide as a full-screen section (1920x1080px, 16:9 aspect ratio)
3. Beautiful, distinctive design following the frontend-design skill principles
4. Smooth transitions and animations
5. Creative typography and color usage
6. NO generic AI aesthetics - make it UNFORGETTABLE

Output the complete HTML code including all necessary CSS and JavaScript.
"""
        return context
    
    def _extract_html(self, response_text: str) -> str:
        """Extract HTML from Claude's response"""
        if "```html" in response_text:
            html_start = response_text.find("```html") + 7
            html_end = response_text.find("```", html_start)
            return response_text[html_start:html_end].strip()
        elif "```" in response_text:
            html_start = response_text.find("```") + 3
            html_end = response_text.find("```", html_start)
            return response_text[html_start:html_end].strip()
        else:
            return response_text


if __name__ == "__main__":
    # Test the design skill
    sample_data = {
        "presentation_metadata": {
            "title": "AI技術の最新トレンド",
            "subtitle": "2024年の動向と展望",
            "total_slides": 5,
            "theme_suggestion": "modern",
            "color_palette": ["#1a1a2e", "#16213e", "#0f3460", "#e94560"]
        },
        "slides": [
            {
                "slide_number": 1,
                "slide_type": "title",
                "title": "AI技術の最新トレンド",
                "subtitle": "2024年の動向と展望",
                "content": {}
            }
        ]
    }
    
    skill = DesignSkill()
    output_path = skill.design(sample_data, style="modern")
    print(f"Design generated: {output_path}")
