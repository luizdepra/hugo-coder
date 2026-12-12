# A7s.ai (A7s Analytics)

Add the following section to your Hugo configuration to enable [A7s.ai](https://a7s.ai/) (A7s Analytics):

```toml
[params.a7s]
  siteKey = "your-site-key"
```

## Optional Parameters

```toml
[params.a7s]
  siteKey = "your-site-key"
  urlPrivacy = "standard" # "standard" (default) or "strict"
  scriptURL = "https://a7s.ai/js/a7s-privacy.js" # override when using a first-party proxy
  apiURL = "/api/event" # optional first-party proxy event endpoint (data-api)
  cookieless = false # adds data-cookieless when true
  outboundLinks = false # adds data-outbound-links when true
  fileDownloads = false # adds data-file-downloads when true
  scrollDepth = false # adds data-scroll-depth when true
  hashRouting = false # adds data-hash-routing when true
```

- `siteKey` (required): Your site key (`data-site`).
- `urlPrivacy`: Sets `data-url-privacy` (`"standard"` by default, or `"strict"`).
- `scriptURL`: Overrides the tracker script `src` (defaults to `https://a7s.ai/js/a7s-privacy.js`). Useful for a first-party proxy such as `/js/a7s-privacy.js`.
- `apiURL`: Sets `data-api` when routing events through a first-party proxy endpoint.
- `cookieless`: When `true`, adds `data-cookieless`.
- `outboundLinks`: When `true`, adds `data-outbound-links`.
- `fileDownloads`: When `true`, adds `data-file-downloads`.
- `scrollDepth`: When `true`, adds `data-scroll-depth`.
- `hashRouting`: When `true`, adds `data-hash-routing`.

For full attribute details and first-party proxy setup, see the [A7s.ai script documentation](https://a7s.ai/docs/script).

## Content Security Policy

If you use `[params.csp]`, add `"https://a7s.ai"` (or your first-party proxy origin) to `scriptsrc` and `connectsrc`:

```toml
[params.csp]
  ...
  scriptsrc = [
    ...
    "https://a7s.ai",
  ]
  ...
  connectsrc = [
    ...
    "https://a7s.ai",
    ...
  ]
```
