#!/usr/bin/env fish

# set -x GDAL_HTTP_VERSION GDAL_DISABLE_READDIR_ON_OPEN
for http_ver in "1.1" 2
    for readdir in FALSE EMPTY_DIR
        GDAL_HTTP_VERSION=$http_ver GDAL_DISABLE_READDIR_ON_OPEN=$readdir uv run load_with_defaults.py
    end
end
