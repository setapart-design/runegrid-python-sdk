from __future__ import annotations
from pydantic import BaseModel
from datetime import datetime


class VerifyRequest(BaseModel):
    person_id: str
    claim_type: str
    claim: dict
    requester_id: str


class VerifyResponse(BaseModel):
    person_id: str
    claim_type: str
    result: str                  # VERIFIED | DISPUTED | UNVERIFIABLE
    confidence: float
    evidence_ids: list[str]
    policy_applied: str
    trace_id: str
    verified_at: datetime
    notes: str | None = None


class PersonCreateRequest(BaseModel):
    full_name: str
    email: str
    phone: str | None = None
    location: str | None = None
    country_code: str | None = None


class PersonResponse(BaseModel):
    id: str
    full_name: str
    email: str
    location: str | None = None
    country_code: str | None = None
    created_at: datetime


class ConsentGrantRequest(BaseModel):
    person_id: str
    requester_id: str
    scopes: list[str]
    expires_in_hours: int | None = 24


class ConsentResponse(BaseModel):
    id: str
    person_id: str
    requester_id: str
    scopes: list[str]
    status: str
    granted_at: datetime
    expires_at: datetime | None = None


class TrustScoreResponse(BaseModel):
    person_id: str
    score: float
    band: str                    # high | medium | low
    derived_at: datetime
    evidence_count: int