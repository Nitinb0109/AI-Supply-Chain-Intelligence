from backend.processing.event_extractor import EventExtractor
from backend.processing.risk_analyzer import RiskAnalyzer
from backend.recommendation.recommendation_engine import RecommendationEngine
from backend.llm import ask_llm
from backend.utils.node_mapper import NodeMapper

from Historical_DataBases.VectorDB.scripts.retrieve import retrieve
from Historical_DataBases.Graph.graph_traversal import GraphTraversal


class IntelligenceEngine:
    """
    Complete GraphRAG Pipeline

    News
        ↓
    Event Extraction
        ↓
    FAISS Retrieval
        ↓
    Graph Traversal
        ↓
    Node Mapping
        ↓
    Risk Analysis
        ↓
    Recommendation Engine
        ↓
    Local LLM (Phi-3 Mini)
    """

    def __init__(self):

        self.event_extractor = EventExtractor()
        self.risk_analyzer = RiskAnalyzer()
        self.recommendation_engine = RecommendationEngine()

        print("=" * 60)
        print("Economic Supply Chain Intelligence Engine Loaded")
        print("=" * 60)

        self.graph = GraphTraversal()
        self.node_mapper = NodeMapper()

    def analyze_news(self, article: dict):

        print("\n================ NEW ANALYSIS ================")

        # --------------------------------------------------
        # Step 1 : Event Extraction
        # --------------------------------------------------

        event = self.event_extractor.extract(article)

        print("\nEVENT")
        print(event)

        # --------------------------------------------------
        # Step 2 : Retrieval Query
        # --------------------------------------------------

        query = f"""
Country: {event.get('country', '')}
Route: {event.get('route', '')}
Commodity: {event.get('commodity', '')}
Severity: {event.get('severity', '')}
Summary: {event.get('summary', '')}
"""

        # --------------------------------------------------
        # Step 3 : Vector Retrieval
        # --------------------------------------------------

        try:
            retrieved_nodes = retrieve(query, k=5)

            print("\nRetrieved Nodes")
            print(retrieved_nodes)

        except Exception as e:

            print("Retriever Error:", e)
            retrieved_nodes = []

        # --------------------------------------------------
        # Step 4 : Knowledge Graph Expansion
        # --------------------------------------------------

        try:

            expanded_node_ids = self.graph.expand_retrieved_nodes(
                retrieved_nodes,
                max_depth=2
            )

            affected_nodes = self.node_mapper.map_nodes(
                expanded_node_ids
            )

            print("\nAffected Nodes")
            print(affected_nodes)

        except Exception as e:

            print("Graph Error:", e)

            expanded_node_ids = []
            affected_nodes = []

        # --------------------------------------------------
        # Step 5 : Risk Analysis
        # --------------------------------------------------

        risk = self.risk_analyzer.analyze(event)

        print("\nRisk")
        print(risk)

        # --------------------------------------------------
        # Step 6 : Recommendations
        # --------------------------------------------------

        recommendations = self.recommendation_engine.generate(
            event,
            risk
        )

        print("\nRecommendations")
        print(recommendations)

        # --------------------------------------------------
        # Step 7 : AI Report (Phi-3 Mini)
        # --------------------------------------------------

        prompt = f"""
You are an Energy Supply Chain Intelligence Expert.

Analyze the following supply chain event.

Event:
{event}

Risk:
{risk}

Retrieved Historical Nodes:
{retrieved_nodes}

Affected Supply Chain Nodes:
{affected_nodes}

Recommendations:
{recommendations}

Generate a professional report using markdown.

Include:

# Event Summary

# Historical Context

# Supply Chain Impact

# Risk Assessment

# Business Recommendations

Keep the report between 120 and 180 words.
"""

        try:
            explanation = ask_llm(prompt)
        except Exception as e:
            print("LLM Error:", e)
            
            # Heuristic fallback AI report
            explanation = f"""# Event Summary
{event['summary']}

# Historical Context
{len(retrieved_nodes)} historical events and supply chain nodes were retrieved that are related to this event. Key nodes include: {', '.join([node['name'] for node in retrieved_nodes[:3]])}.

# Supply Chain Impact
The event affects {len(affected_nodes)} nodes across the supply chain, including {', '.join([node['type'] for node in affected_nodes[:3]])}.

# Risk Assessment
The calculated risk score is {risk['risk_score']} ({risk['risk_level']}).

# Business Recommendations
1. {recommendations[0]}
2. {recommendations[1]}
3. {recommendations[2]}
4. {recommendations[3]}"""

        print("\nAI Report Generated")

        # --------------------------------------------------
        # Final Response
        # --------------------------------------------------

        return {
            "status": "success",
            "event": event,
            "risk": risk,
            "retrieved_nodes": retrieved_nodes,
            "affected_nodes": affected_nodes,
            "recommendations": recommendations,
            "ai_explanation": explanation
        }