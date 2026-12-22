"""Pydantic schemas for sessions, intake profiles, risk signals, and chat API."""

from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class CancerTopic(str, Enum):
    BREAST = "breast"
    CERVICAL = "cervical"
    OVARIAN = "ovarian"
    UTERINE = "uterine"
    GENERAL = "general"


class RiskTier(str, Enum):
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"


class IntakeStep(str, Enum):
    GREETING = "greeting"
    AGE = "age"
    FAMILY_HISTORY = "family_history"
    REPRODUCTIVE_HISTORY = "reproductive_history"
    LIFESTYLE = "lifestyle"
    SYMPTOMS = "symptoms"
    COMPLETED = "completed"


class IntakeProfile(BaseModel):
    age: Optional[int] = Field(default=None, ge=12, le=120)
    age_group: Optional[str] = None
    family_history: List[str] = Field(default_factory=list)
    family_history_raw: Optional[str] = None
    reproductive_history_raw: Optional[str] = None
    is_postmenopausal: Optional[bool] = None
    has_hpv_vaccine: Optional[bool] = None
    up_to_date_screening: Optional[bool] = None
    lifestyle_factors: List[str] = Field(default_factory=list)
    lifestyle_raw: Optional[str] = None
    symptoms: List[str] = Field(default_factory=list)
    symptoms_raw: Optional[str] = None


class AwarenessArticle(BaseModel):
    id: str
    title: str
    source: str
    url: str
    topics: List[CancerTopic]
    summary: str


class RiskAssessment(BaseModel):
    tier: RiskTier
    headline: str
    summary: str
    triggered_indicators: List[str] = Field(default_factory=list)
    screening_recommendations: List[str] = Field(default_factory=list)
    relevant_topics: List[CancerTopic] = Field(default_factory=list)
    recommend_doctor_visit: bool = False
    urgent_evaluation_advised: bool = False


class ChatMessage(BaseModel):
    role: str  # "user" | "assistant"
    content: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class QuickReply(BaseModel):
    label: str
    value: str


class SessionState(BaseModel):
    session_id: str
    language: str = "en"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    intake_step: IntakeStep = IntakeStep.GREETING
    guided_mode: bool = True
    profile: IntakeProfile = Field(default_factory=IntakeProfile)
    risk_assessment: Optional[RiskAssessment] = None
    messages: List[ChatMessage] = Field(default_factory=list)


class StartSessionRequest(BaseModel):
    guided_mode: bool = True
    language: str = "en"


class ChatRequest(BaseModel):
    session_id: str
    message: str = Field(..., min_length=1, max_length=4000)
    language: Optional[str] = None


class ChatResponse(BaseModel):
    session_id: str
    language: str = "en"
    rtl: bool = False
    reply: str
    intake_step: IntakeStep
    guided_mode: bool
    profile: IntakeProfile
    risk_assessment: Optional[RiskAssessment] = None
    recommended_articles: List[AwarenessArticle] = Field(default_factory=list)
    quick_replies: List[QuickReply] = Field(default_factory=list)
    mode: str  # "gemini" | "demo"
    disclaimer: str


class VisitPrepRequest(BaseModel):
    target_language: Optional[str] = None


class VisitPrepResponse(BaseModel):
    session_id: str
    language: str
    language_name: str
    rtl: bool = False
    generated_at: str
    profile_summary: List[str]
    risk_tier: str
    risk_headline: str
    risk_summary: str
    screening_notes: List[str]
    questions_for_doctor: List[str]
    disclaimer: str


class ReportAnalysisResponse(BaseModel):
    session_id: str
    report_type: str
    filename: str
    language: str
    rtl: bool = False
    explanation: str
    disclaimer: str
    mode: str


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=3500)
    language: str = "en"
