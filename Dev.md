# Dev

## Install `code-review` module

Dagger v1.x enforces a strict workspace boundary and DLE is down so for now I have to create a symlink in this project to install the `code-review` module.

```sh
mkdir -p .dagger/modules
cp -R ../../../gitlab-ag/tgilkerson/code-review .dagger/modules/
# ln -s /home/tgilkerson/gitlab-ag/tgilkerson/code-review .dagger/modules/code-review

# For now
dagger module install ./.dagger/modules/code-review/review

# Later
dagger module install gitlab.act3.analyticsgateway.com/tgilkerson/code-review/review
```


