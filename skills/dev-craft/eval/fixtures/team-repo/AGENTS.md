# Orders service: notes for agents

- Keep handlers thin; business rules live in `src/`.
- Never edit `infra/`: the platform team owns it.
- Error responses use `{ "error": { "code", "message" } }`.
- Ask in #orders-dev before changing the public API.
