import json
import re
from backend.llm import ask_llm


class EventExtractor:

    def _heuristic_event(self, title, description):
        text = f"{title} {description}".lower()

        route = ""
        commodity = ""
        severity = "Low"

        if "strait of hormuz" in text:
            route = "Strait of Hormuz"
        elif "suez canal" in text:
            route = "Suez Canal"
        elif "red sea" in text:
            route = "Red Sea"
        elif "bab el-mandeb" in text:
            route = "Bab el-Mandeb"

        if "oil" in text or "crude" in text:
            commodity = "Crude Oil"
        elif "lng" in text or "natural gas" in text:
            commodity = "LNG"
        elif "diesel" in text:
            commodity = "Diesel"

        if any(keyword in text for keyword in ["severely disrupt", "closure", "blockade", "shutdown", "attack", "crisis"]):
            severity = "High"
        elif any(keyword in text for keyword in ["threaten", "disrupt", "supply", "risk"]):
            severity = "Medium"

        return {
            "country": "",
            "event_type": "route disruption",
            "route": route,
            "commodity": commodity,
            "severity": severity,
            "summary": f"{title}. {description}".strip()
        }

    def _fallback_event(self, title, description):
        return {
            "country": "",
            "event_type": "",
            "route": "",
            "commodity": "",
            "severity": "Low",
            "summary": f"{title}. {description}".strip()
        }

    def _sanitize_event(self, event, title, description):
        sanitized = {
            "country": str(event.get("country", "") or "").strip(),
            "event_type": str(event.get("event_type", "") or "").strip(),
            "route": str(event.get("route", "") or "").strip(),
            "commodity": str(event.get("commodity", "") or "").strip(),
            "severity": str(event.get("severity", "Low") or "Low").strip() or "Low",
            "summary": str(event.get("summary", "") or f"{title}. {description}").strip() or f"{title}. {description}".strip(),
        }

        if not sanitized["summary"]:
            sanitized["summary"] = f"{title}. {description}".strip()

        if sanitized["severity"].lower() not in {"low", "medium", "high", "critical"}:
            sanitized["severity"] = "Low"

        return sanitized

    def extract(self, article):

        title = str(article.get("title", "") or "")
        description = str(article.get("description", "") or "")

        prompt = f"""
You are an expert in Energy Supply Chain Intelligence.

Analyze the following news article.

Extract the following information and return ONLY valid JSON.

Schema:

{{
    "country": "",
    "event_type": "",
    "route": "",
    "commodity": "",
    "severity": "",
    "summary": ""
}}

News Title:
{title}

News Description:
{description}

Important:
- Return ONLY valid JSON.
- Do not include markdown.
- Do not explain anything.
- Do not use trailing comments.
"""

        try:
            response = ask_llm(prompt)

            cleaned = response.strip()
            cleaned = cleaned.replace("```json", "")
            cleaned = cleaned.replace("```", "").strip()

            try:
                return self._sanitize_event(json.loads(cleaned), title, description)
            except Exception:
                match = re.search(r"\{.*\}", cleaned, re.DOTALL)

                if match:
                    try:
                        return self._sanitize_event(json.loads(match.group(0)), title, description)
                    except Exception:
                        pass

                print("\nLLM returned invalid JSON:")
                print(cleaned)
        except Exception as e:
            print(f"\nLLM failed: {e}")
        
        heuristic = self._heuristic_event(title, description)
        return self._sanitize_event(heuristic, title, description)