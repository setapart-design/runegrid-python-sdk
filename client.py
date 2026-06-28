from __future__ import annotations
import logging
import httpx
from runegrid.sdk.models import (
    VerifyRequest,
    VerifyResponse,
    PersonCreateRequest,
    PersonResponse,
    ConsentGrantRequest,
    ConsentResponse,
    TrustScoreResponse,
)

logger = logging.getLogger(__name__)


class RuneGridClient:
    """
    Official RuneGrid SDK.
    Qalana and all SetApart Labs products use this — never direct HTTP calls.
    Single interface point — ADR-001 Rule 2 enforced here.
    """

    def __init__(self, base_url: str, api_key: str, timeout: float = 10.0) -> None:
        self._base_url = base_url.rstrip("/")
        self._headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "X-RuneGrid-Client": "sdk/1.0.0",
        }
        self._timeout = timeout

    def _url(self, path: str) -> str:
        if self._base_url.endswith("/v1"):
            return f"{self._base_url}{path}"
        return f"{self._base_url}/v1{path}"

    # ── Identity ──────────────────────────────────────────────────────────

    async def create_person(self, request: PersonCreateRequest) -> PersonResponse:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(
                self._url("/people/"),
                json=request.model_dump(),
                headers=self._headers,
            )
            response.raise_for_status()
            return PersonResponse(**response.json())

    async def get_person(self, person_id: str) -> PersonResponse | None:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(
                self._url(f"/people/{person_id}"),
                headers=self._headers,
            )
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return PersonResponse(**response.json())

    async def delete_person(self, person_id: str, reason: str) -> dict:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.delete(
                self._url(f"/people/{person_id}"),
                json={"reason": reason},
                headers=self._headers,
            )
            response.raise_for_status()
            return response.json()

    async def export_person_data(self, person_id: str) -> dict:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(
                self._url(f"/people/{person_id}/export"),
                headers=self._headers,
            )
            response.raise_for_status()
            return response.json()

    # ── Credentials ───────────────────────────────────────────────────────

    async def verify(self, request: VerifyRequest) -> VerifyResponse:
        """Synchronous verification — blocks until result is available."""
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(
                self._url("/credentials/verify"),
                params={"sync": "true"},
                json=request.model_dump(),
                headers=self._headers,
            )
            response.raise_for_status()
            return VerifyResponse(**response.json())

    async def verify_async(self, request: VerifyRequest) -> dict:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(
                self._url("/credentials/verify"),
                json=request.model_dump(),
                headers=self._headers,
            )
            response.raise_for_status()
            return response.json()

    async def get_job_status(self, job_id: str) -> dict:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(
                self._url(f"/jobs/{job_id}"),
                headers=self._headers,
            )
            response.raise_for_status()
            return response.json()

    # ── Consent ───────────────────────────────────────────────────────────

    async def grant_consent(self, request: ConsentGrantRequest) -> ConsentResponse:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(
                self._url("/consent/request"),
                json=request.model_dump(),
                headers=self._headers,
            )
            response.raise_for_status()
            return ConsentResponse(**response.json())

    async def revoke_consent(self, consent_id: str, reason: str = "") -> None:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(
                self._url("/consent/revoke"),
                json={"consent_id": consent_id, "reason": reason},
                headers=self._headers,
            )
            response.raise_for_status()

    # ── Trust ─────────────────────────────────────────────────────────────

    async def get_trust_score(
        self,
        person_id: str,
        requester_id: str = "sdk",
    ) -> TrustScoreResponse | None:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(
                self._url(f"/trust/score/{person_id}"),
                params={"requester_id": requester_id},
                headers=self._headers,
            )
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return TrustScoreResponse(**response.json())

    # ── Policy ────────────────────────────────────────────────────────────

    async def get_jurisdictions(self) -> list[dict]:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(
                self._url("/policy/jurisdictions"),
                headers=self._headers,
            )
            response.raise_for_status()
            payload = response.json()
            return payload.get("jurisdictions", [])

    async def get_verification_profiles(self) -> list[dict]:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(
                self._url("/policy/profiles"),
                headers=self._headers,
            )
            response.raise_for_status()
            payload = response.json()
            return payload.get("profiles", [])

    # ── Webhooks ──────────────────────────────────────────────────────────

    async def register_webhook(self, url: str, events: list[str]) -> dict:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(
                self._url("/webhooks"),
                json={"url": url, "events": events},
                headers=self._headers,
            )
            response.raise_for_status()
            return response.json()

    # ── Availability ──────────────────────────────────────────────────────

    async def get_availability(self, person_id: str) -> dict | None:
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.get(
                self._url(f"/availability/{person_id}"),
                headers=self._headers,
            )
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return response.json()
