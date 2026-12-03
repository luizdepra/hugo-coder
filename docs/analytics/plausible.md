# Plausible Analytics

```toml
[params.plausibleAnalytics]
  domain = "example.com"
  serverURL = "plausible.io" # (optional) Replace if you use a custom domain
```

## Self-hosted Plausible and CSP

If you host Plausible yourself, set `serverURL` to your server's host name, without `https://`:

```toml
[params.plausibleAnalytics]
  domain = "example.com"
  serverURL = "plausible.example.com"
```

Content Security Policy (CSP) is optional. If you enable it, allow your Plausible host in both `scriptsrc` and `connectsrc`:

```toml
[params.csp]
  scriptsrc = [
    "'self'",
    "https://plausible.example.com"
  ]
  connectsrc = [
    "'self'",
    "https://plausible.example.com"
  ]
  # Set the other CSP directives too: see the CSP section in configurations.md
```

Skip this part if you do not use CSP. The theme only adds the policy when `[params.csp]` is set. See [CSP](../configurations.md#csp) for all the required directives.
