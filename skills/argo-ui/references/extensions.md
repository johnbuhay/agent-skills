# Argo CD UI extensions

Upstream: argo-cd `docs/developer-guide/extensions/`. Code: `ui/src/app/shared/services/extensions-service.ts`, `server/server.go`.

## Loading

argocd-server walks `/tmp/extensions/`, concatenates files matching `^extension(.*)\.js$` (symlinked files are skipped), wraps each in try/catch and serves them as `/extensions.js`.

Globals available: `React`, `ReactDOM`, `ReactJSXRuntime`, `Moment`, `extensionsAPI`.

## Registration

| Method | Arguments | Component props |
|---|---|---|
| `registerResourceExtension` | component, group glob, kind glob, tabTitle, `{icon}?` | application, resource, tree |
| `registerSystemLevelExtension` | component, title, path, icon | none |
| `registerAppViewExtension` | component, title, icon, `shouldDisplay(app)?` | application, tree |
| `registerStatusPanelExtension` | component, title, id, flyout? | application, openFlyout (flyout: application, tree) |
| `registerTopBarActionMenuExt` | component, title, id, flyout, shouldDisplay?, iconClassName?, isMiddle? | application, tree, openFlyout (flyout: application, tree) |

The upstream doc shows a different signature for `registerSystemLevelExtension`; follow the code. Use group `**` to include the core (empty) group. Application tabs are resource extensions for `argoproj.io` / `Application`.

## Minimal extension (`extension-hello.js`)

```javascript
((window) => {
  const Tab = ({ resource }) =>
    window.React.createElement("div", null, "Replicas: " + (resource.spec && resource.spec.replicas));
  window.extensionsAPI.registerResourceExtension(Tab, "apps", "Deployment", "Replicas", {
    icon: "fa-clone",
  });
})(window);
```

With webpack and JSX:

```javascript
module.exports = {
  output: { filename: "extension-hello.js" },
  externals: {
    react: "React",
    "react-dom": "ReactDOM",
    "react/jsx-runtime": "ReactJSXRuntime",
    moment: "Moment",
  },
};
```

Argo CD v3.6.7 ships React 19. Rebuild and test extensions written for an older React, especially if they bundle their own JSX runtime.

## Deploy with the argo-helm chart

```yaml
server:
  extensions:
    enabled: true
    extensionList:
      - name: extension-hello
        env:
          - name: EXTENSION_URL
            value: https://example.com/releases/v1.0.0/extension.tar
          - name: EXTENSION_CHECKSUM_URL
            value: https://example.com/releases/v1.0.0/extension_checksums.txt
```

An init container (`argocd-extension-installer`) downloads into `/tmp/extensions`. A change rolls argocd-server (mutating). Private sources: see the installer's README.

## Proxy extensions (beta)

```yaml
configs:
  params:
    server.enable.proxy.extension: "true"
  cm:
    extension.config: |
      extensions:
        - name: metrics
          backend:
            connectionTimeout: 2s
            services:
              - url: http://metrics-backend.argocd.svc:9003
  rbac:
    policy.csv: |
      p, role:viewer, extensions, invoke, metrics, allow
      g, <group>, role:viewer
```

- Served at `<argocd>/extensions/<name>`.
- Requests need the `argocd.token` cookie and headers `Argocd-Application-Name: <namespace>:<app>` and `Argocd-Project-Name`.
- The user needs `applications, get` on the app and `extensions, invoke` on the extension.
- Several backends: each `services` entry needs `cluster.name` or `cluster.server`.
- Header values starting with `$` are read from `argocd-secret`.
- Enabling the flag needs a server restart; `extension.config` changes apply without one.

## Security

- A UI extension runs in the Argo CD origin with the viewer's session. It can call any API the viewer can. Review source, pin version and checksum, host the artifact yourself.
- Anyone who can change server init containers, volumes or the extension list can inject script into every user's UI.
- The proxy strips `Cookie` and `Authorization` before forwarding. The backend must still check that the `Argocd-*` headers match what the request asks for, and accept traffic only from argocd-server (NetworkPolicy or mesh authorization).
