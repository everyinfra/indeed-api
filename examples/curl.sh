#!/usr/bin/env bash
# Indeed API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Indeed API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search "python developer"
#   bash examples/curl.sh profile https://www.indeed.com/cmp/Microsoft # 公司 /cmp/ 链接 / a /cmp/ company url
#   bash examples/curl.sh company_reviews Microsoft                    # 公司短名 / a company name
#   bash examples/curl.sh salaries Microsoft                           # 公司短名 / a company name
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|profile|company_reviews|salaries> <value>"}
value=${2:?"value: a keyword, a company url or a company name"}

case "$action" in
  search)                     params="{\"keyword\":\"$value\"}" ;;
  profile)                    params="{\"url\":\"$value\"}" ;;
  company_reviews | salaries) params="{\"company\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, profile, company_reviews or salaries)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"indeed\",\"action\":\"$action\",\"params\":$params}"
echo
