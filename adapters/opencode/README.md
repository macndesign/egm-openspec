# opencode adapter

Generates a combined `opencode.json` for the egm-openspec plugin and, optionally, the EGM Goldfish
reviewers. Full details, limits, and verification commands are in
[`../../references/opencode.md`](../../references/opencode.md).

```sh
# 1. EGM reviewers (experimental), from an elephant-goldfish-model checkout
python3 elephant-goldfish-model/adapters/opencode/install.py ~/egm-opencode

# 2. egm-openspec, merging the EGM config
python3 adapters/opencode/install.py ~/egm-openspec-oc \
  --egm-config ~/egm-opencode/opencode.json

# 3. Run from the project
cd <project>
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode --agent egm-openspec
```

The installer writes `opencode.json` and `installation.json` into a new directory and refuses to
overwrite. `--egm-config` is optional; without it, the plugin works but the Goldfish reviews are not
registered.

Verify without model calls:

```sh
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode debug config
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode debug skill
OPENCODE_CONFIG=~/egm-openspec-oc/opencode.json opencode debug agent egm-openspec
```
