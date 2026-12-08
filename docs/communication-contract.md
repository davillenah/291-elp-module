# Communication contract 1.0

The only agreement between harnesses. Each discipline keeps its own engine.

## Envelope
```json
{
  "contract_version": "1.0",
  "discipline": "earthing-lightning",
  "project": "reference-project",
  "module": {"id": "design-basis", "version": "1.0.0"},
  "revision": "<sha256 of outputs>",
  "outputs": [{"name": "earthing.earth_resistance", "value": 1.8, "unit": "ohm", "origin": "calculated", "status": "preliminary"}],
  "requests": [{"name": "structure.roof_geometry", "from_discipline": "civil-structural", "reason": "roof geometry for the air termination"}]
}
```

| Field | Rule |
|---|---|
| `name` | dotted lower_snake_case, unique in the envelope |
| `unit` | mandatory; `-` if dimensionless |
| `origin` | `input`, `calculated`, `declared` |
| `status` | `preliminary` (default), `verified` |
| `revision` | content hash; a mismatch rejects the file |

## Exchange file
`.earthinglightningharness/build/exchange.json` holds `discipline`, `project` and `modules` (a list of envelopes). It also holds
`synthetic_data: true` when the inputs are invented; such a file is never handed over.

## Consuming another discipline
Save one envelope as JSON, list it in `project.json` under `imports`, and require its output names.

## Validation and change
- `schemas/envelope.schema.json` describes the structure for consumers in any language.
- `python -m earthinglightningharness validate <file>` rejects non-compliant files.
- Each run lists the outputs that changed since the previous one.
- A different major `contract_version` is rejected.

## Current limits
- `imports` reads single envelopes, not a whole exchange file.
- `requests` are transported and validated, but nothing answers them automatically yet.
- The revision detects accidental edits; it is not a signature.
