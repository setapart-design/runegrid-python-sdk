# runegrid

Official Python SDK for the [RuneGrid](https://runegrid.ai) Universal Trust Infrastructure API.

## Installation

```bash
pip install runegrid
```

## Quick Start

```python
from runegrid.sdk import RuneGridClient

client = RuneGridClient(
    base_url="https://api.runegrid.ai",
    api_key="rg_live_...",
)

result = client.verify(
    person_id="uuid",
    claim_type="employment",
    claim={
        "employer_name": "Salesforce",
        "start_date": "2021-01",
    },
)

print(result.confidence_score)
```

## Documentation

- [API Reference](https://api.runegrid.ai/docs)
- [Developer Hub](https://runegrid.ai/developers)
- [Marketplace](https://runegrid.ai/marketplace)

## Support

- [Contact](https://runegrid.ai/contact)
- [Trust Center](https://runegrid.ai/trust)

## License

MIT — see [LICENSE](./LICENSE)
