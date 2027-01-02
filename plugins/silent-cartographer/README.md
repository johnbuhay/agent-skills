# Silent Cartographer

Review, diagnose or change Helm charts with the bundled chart skeleton,
reference guides and chart specialist.

```text
/plugin marketplace add johnbuhay/agent-skills
/plugin install silent-cartographer@johnbuhay-marketplace
```

Try `/silent-cartographer:x-helm-style Review this chart PR`. Reviews and
diagnosis stay read-only. Ask explicitly for changes to enter implementation
mode. For independent work, select `silent-cartographer:silent-cartographer`.

Local checks use Helm. The optional software-craftsmanship plugin supplies
additional design guidance. Argo installation values and operational issues
belong to argoproj when available.
