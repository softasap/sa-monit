sa-monit
========

[![Build Status](https://github.com/softasap/sa-monit/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-monit/actions?query=workflow%3ACI)
[![License: MIT](https://img.shields.io/badge/license-MIT%20License-brightgreen.svg)](https://opensource.org/licenses/MIT)

Pro-active single host monitoring using [monit](https://mmonit.com/monit/).
The role installs monit from the distro repositories (apt on Debian/Ubuntu,
EPEL 9 on EL, apk on Alpine), seeds `/etc/monit/conf-available` with preset
check configs and enables the requested presets in
`/etc/monit/conf-enabled`. Configuration changes restart the monit daemon
via handler (skipped in containers via the `docker_test` flag).

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9 (monit from EPEL 9), Alpine 3.19+ (monit 5.33 from the
community repo).

Note: the legacy pinned-version install path (`monit_version` + Ubuntu
pool `.deb` download + OpenSSL 1.0.2 source build, needed only for
ubuntu 14.04/16.04 era platforms) was removed with this modernization —
monit now always comes from the distro repositories, which track current
upstream releases (5.33–6.x depending on the platform). For a specific
upstream version on any platform, deploy it before this role or extend the
role with a package-source task.

Example of usage

Simple

```
  roles:
    - {
        role: "sa-monit"
      }
```

Advanced:

```yaml
  roles:
    - {
        role: "sa-monit",
        monit_presets: ["basic", "basic_nginx"],
        monit_gui_user: admin,
        monit_gui_password: xeR5hSdSQcCnFVLV8PLy
      }
```

Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `monit_presets` | `["basic"]` | Preset check configs enabled under conf-enabled (`basic`, `basic_nginx`, `basic_mongo`, `basic_elasticsearch`, `basic_hashicorp_vault`) |
| `monit_gui_user` | `admin` | monit httpd basic-auth user (port 2812, set by the `basic` preset) |
| `monit_gui_password` | (built-in) | monit httpd basic-auth password |
| `monit_mailserver` | unset | When set (plus optional `monit_mailserver_port`, `monit_notify_email`), the `basic` preset also configures alert mail |

Usage with ansible galaxy workflow
----------------------------------

If you installed the sa_monit role using the command

`
   ansible-galaxy install softasap.sa_monit
`

the role will be available in the folder `roles/softasap.sa_monit`
(with older galaxy clients: `library/softasap.sa_monit`).
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa_monit"
       }

```


Testing (molecule)
------------------

Tests run through the repo Poetry environment (molecule 25.1.0, ansible 2.18.x):

```
poetry install
make molecule-libvirt    # full cycle: ubuntu2404, debian13, rocky9, alpine319 (KVM/libvirt)
make molecule-docker     # full cycle: geerlingguy ubuntu2404 + ubuntu2604 containers
```

The libvirt (default) scenario verifies package install, conf layout,
service enablement (systemd platforms) and `monit -t` config syntax.
The docker scenario is what GitHub Actions runs (no KVM on runners); it
checks everything except systemd-dependent asserts.

CI/CD
-----

`.github/workflows/ci.yml` lints (yamllint + ansible-lint, via the Poetry env)
and runs the docker molecule scenario on pushes to master/develop and PRs.
`.github/workflows/release.yml` imports the role into Ansible Galaxy on
version tags and refreshes the legacy `sa-monit` galaxy name — it needs the
`GALAXY_API_KEY` repository secret (sync with `make galaxy-secret`).

Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
