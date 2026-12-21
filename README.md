# Awesome Google Cloud

Validate a two-revision traffic split before a Cloud Run rollout.

## Decision

An immediate switch gives every request the new version. A gradual rollout lets operators compare error rates while the original revision still serves traffic. Set the candidate share to zero for a rollback.

## Reading path

1. [Plan a rollback](https://docs.cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration)
2. [Identify revisions](https://cloud.google.com/run/docs/managing/revisions)
3. [Check container health](https://cloud.google.com/run/docs/configuring/healthchecks)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def split(stable, candidate, share):
    if stable == candidate or type(share) != int or not 0 <= share <= 100:
        raise ValueError("use distinct revisions and a whole percentage")
    return {stable: 100 - share, candidate: share}

assert split("a","b",5) == {"a":95,"b":5}
assert split("a","b",0)["a"] == 100
assert split("a","b",100)["a"] == 0
```

## Limitations

This exercise calculates whole percentages only. It cannot predict how individual requests are routed. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
