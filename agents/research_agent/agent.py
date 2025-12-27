"""
Research Agent - Sub-Agent for Web Research

This agent conducts comprehensive web research on specified topics,
extracting and structuring high-quality information for presentation development.
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
from anthropic import Anthropic
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()


class ResearchAgent:
    """
    Research Agent that conducts web research using Claude and web APIs.
    Operates with an isolated context window as a sub-agent.
    """
    
    def __init__(self):
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.model = os.getenv("RESEARCH_AGENT_MODEL", "claude-sonnet-4")
        self.max_tokens = int(os.getenv("MAX_TOKENS", "4096"))
        self.search_api_key = os.getenv("SEARCH_API_KEY")
        self.search_engine_id = os.getenv("SEARCH_ENGINE_ID")
        
        # Load system prompt
        prompt_path = os.path.join(os.path.dirname(__file__), "system_prompt.md")
        with open(prompt_path, 'r', encoding='utf-8') as f:
            self.system_prompt = f.read()
    
    def web_search(self, query: str, num_results: int = 10) -> List[Dict[str, str]]:
        """
        Perform web search using Google Custom Search API
        """
        if not self.search_api_key or not self.search_engine_id:
            # Fallback: return mock data for development
            return self._mock_search_results(query)
        
        url = "https://www.googleapis.com/customsearch/v1"
        params = {
            "key": self.search_api_key,
            "cx": self.search_engine_id,
            "q": query,
            "num": num_results
        }
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for item in data.get("items", []):
                results.append({
                    "title": item.get("title", ""),
                    "url": item.get("link", ""),
                    "snippet": item.get("snippet", "")
                })
            return results
        except Exception as e:
            print(f"Search error: {e}")
            return self._mock_search_results(query)
    
    def _mock_search_results(self, query: str) -> List[Dict[str, str]]:
        """Mock search results for development/testing"""
        return [
            {
                "title": f"Result 1 for {query}",
                "url": "https://example.com/1",
                "snippet": "Sample content about the topic..."
            }
        ]
    
    def extract_content(self, url: str) -> Optional[str]:
        """
        Extract main content from a URL
        """
        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (compatible; ResearchBot/1.0)"
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            
            # Clean up whitespace
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            # Limit length
            return text[:5000] if len(text) > 5000 else text
        except Exception as e:
            print(f"Content extraction error from {url}: {e}")
            return None
    
    def research(self, topic: str, depth: str = "comprehensive") -> Dict[str, Any]:
        """
        Conduct research on the specified topic
        
        Args:
            topic: The research topic
            depth: Research depth ("quick", "standard", "comprehensive")
        
        Returns:
            Structured research data as a dictionary
        """
        # Perform web searches
        search_results = self.web_search(topic, num_results=10)
        
        # Extract content from top sources
        source_contents = []
        for result in search_results[:5]:  # Top 5 results
            content = self.extract_content(result["url"])
            if content:
                source_contents.append({
                    "title": result["title"],
                    "url": result["url"],
                    "content": content
                })
        
        # Use Claude to analyze and structure the research
        research_context = self._build_research_context(topic, search_results, source_contents)
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=self.system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": research_context
                }
            ]
        )
        
        # Parse Claude's response
        response_text = message.content[0].text
        
        # Try to extract JSON from the response
        try:
            # Look for JSON in code blocks or raw text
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
            
            research_data = json.loads(json_str)
        except json.JSONDecodeError:
            # Fallback: create structured data
            research_data = {
                "topic": topic,
                "research_date": datetime.now().isoformat(),
                "summary": response_text[:500],
                "key_points": [],
                "statistics": [],
                "notable_quotes": [],
                "visual_suggestions": []
            }
        
        # Save research results
        output_dir = os.path.join(os.getenv("OUTPUT_DIR", "./output"), "research")
        os.makedirs(output_dir, exist_ok=True)
        
        output_path = os.path.join(output_dir, f"{topic.replace(' ', '_')}_research.json")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(research_data, f, indent=2, ensure_ascii=False)
        
        print(f"Research completed. Results saved to: {output_path}")
        
        return research_data
    
    def _build_research_context(
        self, 
        topic: str, 
        search_results: List[Dict], 
        source_contents: List[Dict]
    ) -> str:
        """Build context for Claude's research analysis"""
        context = f"""Please conduct comprehensive research on the following topic:

TOPIC: {topic}

SEARCH RESULTS:
"""
        for i, result in enumerate(search_results, 1):
            context += f"\n{i}. {result['title']}\n   URL: {result['url']}\n   Snippet: {result['snippet']}\n"
        
        context += "\n\nSOURCE CONTENTS:\n"
        for i, source in enumerate(source_contents, 1):
            context += f"\n{i}. {source['title']}\n   URL: {source['url']}\n   Content: {source['content'][:1000]}...\n"
        
        context += """

Based on the above information, please provide a comprehensive research analysis in the JSON format specified in your system prompt. Focus on:
1. Key insights and main points about the topic
2. Important statistics and data
3. Notable quotes from authoritative sources
4. Suggestions for visual elements (charts, diagrams, images)

Ensure all information is accurately attributed to sources and properly structured for presentation development.
"""
        return context


if __name__ == "__main__":
    # Test the research agent
    agent = ResearchAgent()
    results = agent.research("AI技術の最新トレンド")
    print(json.dumps(results, indent=2, ensure_ascii=False))
