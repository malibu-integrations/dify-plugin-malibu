# dify-plugin-malibu

Official Dify model provider plugin for [Malibu](https://malibu.tech), an OpenAI-compatible router serving 52+ uncensored, hardware-attested Intel TDX / NVIDIA TEE, and frontier models.

Get an API key at [malibu.tech/console/keys](https://malibu.tech/console/keys/?ref=ghdify) (1M free tokens/day on `zai-org/glm-5.3-flash-uncensored`, plus Malibu Plans: Starter Plan, Builder Plan, Pro Plan, Max Plan).

## Predefined Models

- `deepseek/deepseek-v4.1-flash`
- `deepseek/deepseek-v4.1-flash-uncensored`
- `deepseek/deepseek-v4.1-flash-uncensored-tee`
- `zai-org/glm-5.3-flash-uncensored`
- `moonshotai/kimi-k3.1-pro-uncensored`
- `qwen-4-35b-a3b-uncensored`
- `claude-sonnet-5-5`
- `gpt-6.2-astra`

You can also add any other model ID from `https://api.malibu.tech/v1/models` using Dify's customizable model option.

## Setup in Dify

1. Install this plugin in Dify (`Plugins -> Install from GitHub` -> `malibu-integrations/dify-plugin-malibu`).
2. Open `Settings -> Model Provider -> Malibu`.
3. Paste your API key from https://malibu.tech/console/keys/?ref=ghdify and leave the base URL as `https://api.malibu.tech/v1`.

## Links

- API Keys: https://malibu.tech/console/keys/?ref=ghdify
- Endpoint: `https://api.malibu.tech/v1`
- Agent Skill: https://get.malibu.tech/skill.md
