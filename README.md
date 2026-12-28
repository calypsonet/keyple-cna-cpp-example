# keyple-cna-cpp-example

This repository contains demonstration code for Calypso Networks Association (CNA) Keyple C++ libraries.

## Examples

- [`storagecard-pcsc`](./storagecard-pcsc): storage card detection (MIFARE Ultralight, MIFARE Classic 1K,
  ST25/SRT512) combined with Calypso card selection, through PC/SC contactless readers.

## Building with Conan

This repository is a plain [Conan](https://conan.io/) application (`conanfile.py`): it is built with `conan build`
and never packaged. Dependencies (`keyple-util-cpp-lib`, `keypop-reader-cpp-api`, `keypop-calypso-card-cpp-api`,
`keypop-storagecard-cpp-api`, `keyple-service-cpp-lib`, `keyple-card-calypso-cpp-lib`, `keyple-plugin-pcsc-cpp-lib`
and `keyple-card-cna-storagecard-cpp-lib`) are resolved via Conan instead of `FetchContent`.

As a private CNA example, `keyple-card-cna-storagecard-cpp-lib` resolves through the `calypsonet-cpp-conan-recipes`
[local-recipes-index](https://docs.conan.io/2/devops/devops_local_recipes_index.html), in addition to the public
`keyple`/`keypop` indexes:

```sh
git clone https://github.com/eclipse-keypop/keypop-cpp-conan-recipes
git clone https://github.com/eclipse-keyple/keyple-cpp-conan-recipes
git clone https://github.com/calypsonet-member/calypsonet-cpp-conan-recipes
conan remote add keypop ./keypop-cpp-conan-recipes --type=local-recipes-index
conan remote add keyple ./keyple-cpp-conan-recipes --type=local-recipes-index
conan remote add calypsonet ./calypsonet-cpp-conan-recipes --type=local-recipes-index
```

### GitHub token

The sources of `keyple-card-cna-storagecard-cpp-lib` are in a private repository. When Conan has to build that
library and does not have its sources in cache (typically on the first build, or after a recipe update), it downloads
them from GitHub using the token in the `CALYPSONET_GITHUB_TOKEN` environment variable, or `GITHUB_TOKEN` if the
former is not set. The token must have read access to `calypsonet-member/keyple-card-cna-storagecard-cpp-lib`. Set it
before running `conan build`:

- Linux/macOS:
  ```bash
  export CALYPSONET_GITHUB_TOKEN="<your token>"
  ```
- Windows (PowerShell):
  ```powershell
  $env:CALYPSONET_GITHUB_TOKEN = "<your token>"
  ```

Without a token, the build fails with a `NotFoundException: Not found: https://github.com/calypsonet-member/...`
error, because GitHub hides private repositories from unauthenticated requests.

### Local development

Use `conan build` to configure/compile in-tree, in a regular `build/` folder you can inspect, rerun and debug
against (and which generates a `CMakeUserPresets.json` for IDE integration):

```bash
conan build . --build=missing
```

Dependencies are shared libraries by default, so before running the executable you must load the run
environment Conan generated for it (it puts the dependencies' `.so`/`.dll` on
`LD_LIBRARY_PATH`/`PATH`) — otherwise it fails to start with a missing-library error:

- Linux/macOS:
  ```bash
  source build/Release/generators/conanrun.sh
  ./build/Release/bin/Main_MultiTech_ScheduledSelection_Pcsc
  ```
- Windows (PowerShell):
  ```powershell
  & .\build\generators\conanrun.ps1
  .\build\bin\Release\Main_MultiTech_ScheduledSelection_Pcsc.exe
  ```

Alternatively, build everything statically to get a single self-contained executable that needs no run
environment at all:

```bash
conan build . -o "*:shared=False" --build=missing
```

### Conan profile

Builds use your default Conan profile. If you don't have one yet, create it with:

```bash
conan profile detect
```
