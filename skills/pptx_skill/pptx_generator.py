"""
PPTX Skill - PowerPoint Generation

Based on Anthropic's official pptx skill.
Converts structured presentation content into PowerPoint files using python-pptx.
"""

import json
import os
from typing import Dict, List, Any, Tuple
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from dotenv import load_dotenv

load_dotenv()


class PPTXSkill:
    """
    PPTX Skill for creating PowerPoint presentations.
    Converts structured content and HTML designs into .pptx files.
    """
    
    def __init__(self):
        self.slide_width = Inches(10)
        self.slide_height = Inches(7.5)
    
    def generate(
        self,
        presentation_data: Dict[str, Any],
        output_filename: str = None
    ) -> str:
        """
        Generate PowerPoint presentation from structured data
        
        Args:
            presentation_data: Structured presentation content
            output_filename: Optional custom filename
        
        Returns:
            Path to generated PPTX file
        """
        # Create presentation
        prs = Presentation()
        prs.slide_width = self.slide_width
        prs.slide_height = self.slide_height
        
        metadata = presentation_data.get("presentation_metadata", {})
        slides_data = presentation_data.get("slides", [])
        
        # Generate each slide
        for slide_data in slides_data:
            self._create_slide(prs, slide_data, metadata)
        
        # Save presentation
        output_dir = os.path.join(os.getenv("OUTPUT_DIR", "./output"), "presentations")
        os.makedirs(output_dir, exist_ok=True)
        
        if not output_filename:
            topic = metadata.get("title", "presentation")
            output_filename = f"{topic.replace(' ', '_')}.pptx"
        
        output_path = os.path.join(output_dir, output_filename)
        prs.save(output_path)
        
        print(f"PowerPoint generated. File saved to: {output_path}")
        
        return output_path
    
    def _create_slide(
        self,
        prs: Presentation,
        slide_data: Dict[str, Any],
        metadata: Dict[str, Any]
    ):
        """Create a single slide based on slide data"""
        slide_type = slide_data.get("slide_type", "content")
        layout = slide_data.get("layout", "single_column")
        
        # Choose appropriate slide layout
        if slide_type == "title":
            slide = prs.slides.add_slide(prs.slide_layouts[0])  # Title slide
            self._populate_title_slide(slide, slide_data, metadata)
        elif slide_type == "section":
            slide = prs.slides.add_slide(prs.slide_layouts[2])  # Section header
            self._populate_section_slide(slide, slide_data)
        else:
            slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and content
            self._populate_content_slide(slide, slide_data, metadata)
    
    def _populate_title_slide(
        self,
        slide,
        slide_data: Dict[str, Any],
        metadata: Dict[str, Any]
    ):
        """Populate title slide"""
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        title.text = slide_data.get("title", metadata.get("title", ""))
        
        subtitle_text = slide_data.get("subtitle", metadata.get("subtitle", ""))
        if subtitle_text:
            subtitle.text = subtitle_text
        
        # Apply formatting
        self._apply_title_formatting(title, metadata)
    
    def _populate_section_slide(
        self,
        slide,
        slide_data: Dict[str, Any]
    ):
        """Populate section header slide"""
        title = slide.shapes.title
        title.text = slide_data.get("title", "")
        
        if slide_data.get("subtitle"):
            content = slide.placeholders[1]
            content.text = slide_data.get("subtitle")
    
    def _populate_content_slide(
        self,
        slide,
        slide_data: Dict[str, Any],
        metadata: Dict[str, Any]
    ):
        """Populate content slide"""
        title = slide.shapes.title
        title.text = slide_data.get("title", "")
        
        content = slide_data.get("content", {})
        
        # Add main content
        body_shape = slide.shapes.placeholders[1]
        text_frame = body_shape.text_frame
        text_frame.clear()
        
        # Add main points
        main_points = content.get("main_points", [])
        for i, point in enumerate(main_points):
            if i == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.add_paragraph()
            
            p.text = point
            p.level = 0
            p.font.size = Pt(18)
        
        # Add supporting details
        supporting_details = content.get("supporting_details", [])
        for detail in supporting_details:
            p = text_frame.add_paragraph()
            p.text = detail
            p.level = 1
            p.font.size = Pt(14)
        
        # Add statistics if present
        statistics = content.get("statistics", [])
        if statistics:
            for stat in statistics:
                p = text_frame.add_paragraph()
                p.text = f"{stat.get('label')}: {stat.get('value')}"
                p.level = 0
                p.font.size = Pt(20)
                p.font.bold = True
        
        # Add quotes if present
        quotes = content.get("quotes", [])
        if quotes:
            for quote in quotes:
                p = text_frame.add_paragraph()
                p.text = f'"{quote.get("text")}"'
                p.level = 0
                p.font.size = Pt(16)
                p.font.italic = True
                
                # Add attribution
                p = text_frame.add_paragraph()
                p.text = f"— {quote.get('attribution', 'Unknown')}"
                p.level = 1
                p.font.size = Pt(12)
    
    def _apply_title_formatting(
        self,
        title_shape,
        metadata: Dict[str, Any]
    ):
        """Apply formatting to title"""
        text_frame = title_shape.text_frame
        
        for paragraph in text_frame.paragraphs:
            paragraph.alignment = PP_ALIGN.CENTER
            for run in paragraph.runs:
                run.font.size = Pt(44)
                run.font.bold = True
    
    def _parse_color(self, color_str: str) -> RGBColor:
        """Parse color string (hex) to RGBColor"""
        color_str = color_str.lstrip('#')
        r = int(color_str[0:2], 16)
        g = int(color_str[2:4], 16)
        b = int(color_str[4:6], 16)
        return RGBColor(r, g, b)


if __name__ == "__main__":
    # Test the PPTX skill
    sample_data = {
        "presentation_metadata": {
            "title": "AI技術の最新トレンド",
            "subtitle": "2024年の動向と展望",
            "total_slides": 3,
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
            },
            {
                "slide_number": 2,
                "slide_type": "content",
                "title": "主要なトレンド",
                "content": {
                    "main_points": [
                        "生成AI の急速な発展",
                        "マルチモーダルAIの実用化",
                        "AI倫理とガバナンスの重要性"
                    ]
                }
            }
        ]
    }
    
    skill = PPTXSkill()
    output_path = skill.generate(sample_data)
    print(f"Presentation generated: {output_path}")
