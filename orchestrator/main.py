"""
Main Orchestrator - Coordinates PPT Agent Team

This orchestrator manages the workflow of:
1. Research Agent - Conducts web research
2. Content Organizer Agent - Structures content for presentation
3. Design Skill - Creates HTML/CSS designs
4. PPTX Skill - Generates final PowerPoint file
"""

import sys
import os
import json
import argparse
from datetime import datetime

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.research_agent.agent import ResearchAgent
from agents.content_organizer_agent.agent import ContentOrganizerAgent
from skills.design_skill.design import DesignSkill
from skills.pptx_skill.pptx_generator import PPTXSkill
from dotenv import load_dotenv

load_dotenv()


class PPTOrchestrator:
    """
    Main orchestrator for the PPT Agent Team.
    Coordinates sub-agents and skills to create presentations.
    """
    
    def __init__(self):
        print("🚀 Initializing PPT Agent Team...")
        self.research_agent = ResearchAgent()
        self.content_organizer = ContentOrganizerAgent()
        self.design_skill = DesignSkill()
        self.pptx_skill = PPTXSkill()
        print("✅ All agents and skills initialized\n")
    
    def create_presentation(
        self,
        topic: str,
        num_slides: int = 10,
        style: str = "professional",
        output_filename: str = None
    ) -> dict:
        """
        Create a complete presentation from topic to PowerPoint file
        
        Args:
            topic: Presentation topic
            num_slides: Target number of slides
            style: Design style (minimalist, modern, professional, creative)
            output_filename: Optional custom output filename
        
        Returns:
            Dictionary with paths to all generated files
        """
        print(f"📊 Creating presentation on: {topic}")
        print(f"   Slides: {num_slides}")
        print(f"   Style: {style}\n")
        
        results = {
            "topic": topic,
            "started_at": datetime.now().isoformat(),
            "files": {}
        }
        
        # Step 1: Research
        print("🔍 Step 1: Research Agent conducting web research...")
        research_data = self.research_agent.research(topic, depth="comprehensive")
        results["files"]["research"] = research_data
        print(f"✅ Research completed\n")
        
        # Step 2: Content Organization
        print("📝 Step 2: Content Organizer Agent structuring presentation...")
        presentation_data = self.content_organizer.organize(
            research_data,
            num_slides=num_slides,
            style=style
        )
        results["files"]["content"] = presentation_data
        print(f"✅ Content organization completed\n")
        
        # Step 3: Design
        print("🎨 Step 3: Design Skill creating visual design...")
        html_path = self.design_skill.design(presentation_data, style=style)
        results["files"]["design_html"] = html_path
        print(f"✅ Design created: {html_path}\n")
        
        # Step 4: PPTX Generation
        print("📄 Step 4: PPTX Skill generating PowerPoint file...")
        pptx_path = self.pptx_skill.generate(presentation_data, output_filename)
        results["files"]["presentation_pptx"] = pptx_path
        print(f"✅ PowerPoint generated: {pptx_path}\n")
        
        results["completed_at"] = datetime.now().isoformat()
        
        # Save workflow summary
        self._save_summary(results)
        
        print("=" * 60)
        print("🎉 PRESENTATION CREATION COMPLETE!")
        print("=" * 60)
        print(f"Topic: {topic}")
        print(f"Design: {html_path}")
        print(f"PowerPoint: {pptx_path}")
        print("=" * 60)
        
        return results
    
    def _save_summary(self, results: dict):
        """Save workflow summary"""
        output_dir = os.getenv("OUTPUT_DIR", "./output")
        summary_path = os.path.join(output_dir, "workflow_summary.json")
        
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"📋 Workflow summary saved: {summary_path}\n")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="PPT Agent Orchestrator - Create presentations using AI agents"
    )
    parser.add_argument(
        "--topic",
        type=str,
        required=True,
        help="Presentation topic (e.g., 'AI技術の最新トレンド')"
    )
    parser.add_argument(
        "--slides",
        type=int,
        default=10,
        help="Number of slides (default: 10)"
    )
    parser.add_argument(
        "--style",
        type=str,
        default="professional",
        choices=["minimalist", "modern", "professional", "creative"],
        help="Design style (default: professional)"
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Custom output filename (without path)"
    )
    
    args = parser.parse_args()
    
    # Create orchestrator and run
    orchestrator = PPTOrchestrator()
    orchestrator.create_presentation(
        topic=args.topic,
        num_slides=args.slides,
        style=args.style,
        output_filename=args.output
    )


if __name__ == "__main__":
    main()
