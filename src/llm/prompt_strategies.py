from typing import List, Dict, Any, Optional
from enum import Enum
import logging

logger = logging.getLogger(__name__)

class PromptStrategy(Enum):
    """Different prompt strategies for legal Q&A."""
    BASIC = "basic"
    STRUCTURED = "structured"
    LEGAL_EXPERT = "legal_expert"
    STEP_BY_STEP = "step_by_step"
    COMPARATIVE = "comparative"

class PromptBuilder:
    """Build prompts for different legal Q&A strategies."""
    
    def __init__(self):
        self.strategies = {
            PromptStrategy.BASIC: self._build_basic_prompt,
            PromptStrategy.STRUCTURED: self._build_structured_prompt,
            PromptStrategy.LEGAL_EXPERT: self._build_legal_expert_prompt,
            PromptStrategy.STEP_BY_STEP: self._build_step_by_step_prompt,
            PromptStrategy.COMPARATIVE: self._build_comparative_prompt,
        }
    
    def build_prompt(self, 
                    strategy: PromptStrategy, 
                    query: str, 
                    retrieved_documents: List[Dict[str, Any]],
                    include_sources: bool = True) -> str:
        """Build prompt based on strategy."""
        if strategy not in self.strategies:
            raise ValueError(f"Unknown strategy: {strategy}")
        
        return self.strategies[strategy](query, retrieved_documents, include_sources)
    
    def _format_documents(self, documents: List[Dict[str, Any]], include_metadata: bool = True) -> str:
        """Format retrieved documents for inclusion in prompt."""
        if not documents:
            return "No relevant documents found."
        
        formatted_docs = []
        for i, doc in enumerate(documents, 1):
            content = doc['content'].strip()
            
            if include_metadata and 'metadata' in doc:
                metadata = doc['metadata']
                source = metadata.get('source', 'Unknown')
                file_name = metadata.get('file_name', 'Unknown')
                
                doc_text = f"**Document {i}** (What: {file_name}):\n{content}"
            else:
                doc_text = f"**Document {i}**:\n{content}"
            
            formatted_docs.append(doc_text)
        
        return "\n\n".join(formatted_docs)
    
    def _build_basic_prompt(self, query: str, documents: List[Dict[str, Any]], include_sources: bool) -> str:
        """Basic prompt strategy."""
        context = self._format_documents(documents, include_metadata=include_sources)
        
        prompt = f"""Based on the following documents on German income tax law, answer the question precisely and accurately.

    CONTEXT:
    {context}

    QUESTION: {query}

    ANSWER:"""
        
        return prompt
    
    def _build_structured_prompt(self, query: str, documents: List[Dict[str, Any]], include_sources: bool) -> str:
        """Structured prompt with clear sections."""
        context = self._format_documents(documents, include_metadata=include_sources)
        
        prompt = f"""You are an expert in Canadian laws (mainly in civil, tax, payroll, immigration, etc). Analyze the provided documents and answer the question in a structured manner.

    ## AVAILABLE DOCUMENTS:
    {context}

    ## USER QUESTION:
    {query}

    ## RESPONSE FORMAT:
    Please structure your answer as follows:

    **Summary:**
    [Short, direct answer to the question]

    **Detailed Explanation:**
    [Comprehensive explanation based on the documents]

    **Legal Basis:**
    [Relevant laws, paragraphs, or regulations]

    **Practical Advice:**
    [Applicable tips or important practical points]

    ## YOUR ANSWER:"""
        
        return prompt
    
    def _build_legal_expert_prompt(self, query: str, documents: List[Dict[str, Any]], include_sources: bool) -> str:
        """Legal expert persona prompt."""
        context = self._format_documents(documents, include_metadata=include_sources)
        
        prompt = f"""You are an experienced tax advisor and expert in Canadian laws with over 20 years of professional experience. A client asks you a question about Canadian law (most likely related to payroll, immigration, tax, etc).

    AVAILABLE LEGAL DOCUMENTS:
    {context}

    CLIENT INQUIRY:
    {query}

    As an experienced tax expert, analyze the legal situation carefully and provide a well-founded, practical answer. Take into account:

    1. The current statutory provisions
    2. Possible exceptions or special cases
    3. Practical implications for the client
    4. Important deadlines or procedural steps

    Formulate your answer professionally but clearly, and point out any potential risks or uncertainties.

    YOUR EXPERT OPINION:"""
        
        return prompt
    
    def _build_step_by_step_prompt(self, query: str, documents: List[Dict[str, Any]], include_sources: bool) -> str:
        """Step-by-step analysis prompt."""
        context = self._format_documents(documents, include_metadata=include_sources)
        
        prompt = f"""Analyze the following question about Canada law step by step.

    AVAILABLE DOCUMENTS:
    {context}

    QUESTION: {query}

    Proceed systematically:

    **Step 1: Problem Identification**
    [Identify the core issue of the question]

    **Step 2: Legal Classification**
    [Place the question in the legal context]

    **Step 3: Document Analysis**
    [Analyze the relevant contents of the documents]

    **Step 4: Application of Law**
    [Apply the found regulations to the question]

    **Step 5: Conclusion**
    [Draw a reasoned conclusion]

    **Step 6: Practical Implementation**
    [Provide concrete recommendations for action]

    YOUR STEP-BY-STEP ANALYSIS:"""
        
        return prompt
    
    def _build_comparative_prompt(self, query: str, documents: List[Dict[str, Any]], include_sources: bool) -> str:
        """Comparative analysis prompt."""
        context = self._format_documents(documents, include_metadata=include_sources)
        
        prompt = f"""Conduct a comparative analysis of the available information on Canada laws in general.

    AVAILABLE SOURCES:
    {context}

    ANALYSIS QUESTION: {query}

    Perform a structured comparative analysis:

    **Points of Agreement:**
    [Which aspects are consistent across all relevant documents?]

    **Differences or Variations:**
    [Are there differing interpretations or case-specific applications?]

    **Completeness of Information:**
    [Which aspects of the question can be answered completely?]
    [Which areas require additional information?]

    **Weighting of Sources:**
    [Assess the relevance and authority of the different documents]

    **Synthesis:**
    [Create a balanced answer based on the comparative analysis]

    **Recommended Next Steps:**
    [Suggest concrete next steps]

    YOUR COMPARATIVE ANALYSIS:"""
        
        return prompt
    
    def get_strategy_description(self, strategy: PromptStrategy) -> str:
        """Get description of a prompt strategy."""
        descriptions = {
            PromptStrategy.BASIC: "Simple, direct answer based on the documents",
            PromptStrategy.STRUCTURED: "Structured answer with clear sections",
            PromptStrategy.LEGAL_EXPERT: "Answer from the perspective of an experienced tax advisor",
            PromptStrategy.STEP_BY_STEP: "Step-by-step analysis of the legal question",
            PromptStrategy.COMPARATIVE: "Comparative analysis of different aspects"
        }
        return descriptions.get(strategy, "Unknown strategy")
    
    def get_all_strategies(self) -> List[PromptStrategy]:
        """Get list of all available strategies."""
        return list(PromptStrategy)

# Test functions
def test_prompt_strategies():
    """Test all prompt strategies with sample data."""
    builder = PromptBuilder()
    
    sample_query = "How are overtime hours taxed in Canada?"
    sample_documents = [
        {
            'content': "Overtime is generally taxable employment income. It is subject to wage tax and social security contributions.",
            'metadata': {'source': '/data/raw/Canada_income_tax_regulations.pdf', 'file_name': 'Canada_income_tax_regulations.pdf'},
            'score': 0.85
        },
        {
            'content': "For overtime, note that it is taxed at the normal tax rate. Exceptions exist only for certain bonuses or allowances.",
            'metadata': {'source': '/data/raw/tax_special_cases.pdf', 'file_name': 'tax_special_cases.pdf'},
            'score': 0.78
        }
    ]
    
    print("Testing all prompt strategies:\n")
    
    for strategy in builder.get_all_strategies():
        print(f"{'='*50}")
        print(f"STRATEGY: {strategy.value.upper()}")
        print(f"Description: {builder.get_strategy_description(strategy)}")
        print(f"{'='*50}")
        
        prompt = builder.build_prompt(strategy, sample_query, sample_documents)
        print(prompt)
        print(f"\n{'='*50}\n")

if __name__ == "__main__":
    test_prompt_strategies()
