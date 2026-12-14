# Indeed API

[English](#english) · [中文](#中文)

## English

This repo reads public Indeed data with Python or curl. You can search job postings by keyword and read a company's profile, employee reviews, and salaries. You need one EveryInfra API key. You do not need an Indeed account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Indeed API has 5 capabilities, all listed on the platform page: <https://everyinfra.com/en/indeed-api?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/indeed-api.git
cd indeed-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py jobs "python developer" --out jobs.csv
python main.py company https://www.indeed.com/cmp/Microsoft
python main.py reviews Microsoft --out reviews.csv
python main.py salaries Microsoft --out salaries.csv
```

- For `company`, pass a /cmp/<company> link. For `reviews` and `salaries`, pass the company's short name (for example Microsoft) or a /cmp/<company>/ link. Spaces become hyphens; it is not a fuzzy search.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"indeed","action":"search","params":{"keyword":"python developer"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `company_reviews`, and `salaries` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `profile` | $1.39 |
| `company_reviews` | $1.39 |
| `salaries` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_pricing>
- Prices for the 1 other Indeed capability are on the platform page: <https://everyinfra.com/en/indeed-api?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `company` | Company name. |
| `company_url` | The company's page on Indeed. |
| `location` | Location description passed through as is; the format varies by platform. |
| `salary` | Salary, exactly as shown on the posting (may be range text rather than a number). |
| `job_type` | Employment type (full-time / part-time / contract). |
| `company_rating` | Company rating, on a 5-point scale. |
| `company_review_count` | Number of reviews the company has received. |
| `apply_url` | Application link. |
| `is_expired` | Whether the job has been taken down. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/indeed-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_fields_search>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `website` | External website entered by the account or business. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `image_url` | Image link. |
| `size_min` | Lower bound of company size (employee count). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/indeed-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_fields_profile>

#### `company_reviews` (company reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `rating_compensation` | Compensation and benefits rating, on a 5-point scale. |
| `rating_culture` | Company culture rating, on a 5-point scale. |
| `rating_job_security` | Job security rating, on a 5-point scale. |
| `rating_management` | Management rating, on a 5-point scale. |
| `job_title` | Job title. |
| `location` | Location description passed through as is; the format varies by platform. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `is_current_employee` | Whether the reviewer is a current employee (false = former employee). |
| `helpful_count` | Number of times this review was marked "helpful". |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/indeed-api/company_reviews?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_fields_company_reviews>

#### `salaries` (salaries)

| Field | Meaning |
|---|---|
| `job_title` | Job title. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `salary` | Salary, exactly as shown on the posting (may be range text rather than a number). |
| `salary_type` | Salary period (year / month / hour). **Comparing numbers without checking it can be off by an order of magnitude.** |
| `reported_count` | Number of people who reported this item. |
| `company_name` | Company name. |
| `company_salary_count` | Number of samples in the company's salary data. |
| `updated_at` | Time the information was updated. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/indeed-api/salaries?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_fields_salaries>

### FAQ

**Do I need an Indeed account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_faq>

**Can I connect the Indeed API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_faq>.

**What legal points apply when I use Indeed data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Indeed data can I get?**

The EveryInfra Indeed API has 5 capabilities:

- keyword search
- profile or object details
- company reviews
- salaries
- interviews

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/indeed-api?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py jobs "python developer" --out jobs.csv` | 2026-11-29 18:59 | 15 | $0.001389 |
| `python main.py company https://www.indeed.com/cmp/Microsoft` | 2026-11-29 19:31 | 1 | $0.001389 |
| `python main.py reviews Microsoft --out reviews.csv` | 2026-11-29 18:59 | 20 | $0.001389 |
| `python main.py salaries Microsoft --out salaries.csv` | 2026-11-29 18:59 | 17 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Indeed 公开数据：按关键词搜职位，读公司资料、员工评价和薪资。只需一把 EveryInfra API Key，不用 Indeed 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Indeed 共 5 个能力：<https://everyinfra.com/indeed-api?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/indeed-api.git
cd indeed-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py jobs "python developer" --out jobs.csv
python main.py company https://www.indeed.com/cmp/Microsoft
python main.py reviews Microsoft --out reviews.csv
python main.py salaries Microsoft --out salaries.csv
```

- `company` 传 /cmp/<公司> 链接；`reviews`、`salaries` 传公司短名（如 Microsoft）或 /cmp/<公司>/ 链接，公司名里的空格会换成连字符，不做模糊搜索。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"indeed","action":"search","params":{"keyword":"python developer"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`company_reviews`、`salaries` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 公司评价 | `company_reviews` | $1.39 |
| 薪资 | `salaries` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_pricing>
- Indeed 其他 1 个能力的单价见平台页 <https://everyinfra.com/indeed-api?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `company` | 公司名称。 |
| `company_url` | 公司在 Indeed 的页面。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `salary` | 薪酬，原文透传（可能是区间文本而非数值）。 |
| `job_type` | 雇佣类型（全职/兼职/合同工）。 |
| `company_rating` | 公司评分，5 分制。 |
| `company_review_count` | 公司收到的评价数。 |
| `apply_url` | 投递链接。 |
| `is_expired` | 岗位是否已下线。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/indeed-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_fields_search>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `website` | 账号或商家填写的外链网址。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `image_url` | 图片链接。 |
| `size_min` | 公司规模下限（员工数）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/indeed-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_fields_profile>

#### `company_reviews`（公司评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `rating` | 评分。 |
| `rating_compensation` | 薪酬福利评分，5 分制。 |
| `rating_culture` | 企业文化评分，5 分制。 |
| `rating_job_security` | 工作稳定性评分，5 分制。 |
| `rating_management` | 管理层评分，5 分制。 |
| `job_title` | 职位名称。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `country` | 国家或地区。 |
| `is_current_employee` | 评价人是否在职（false = 前员工）。 |
| `helpful_count` | 该评价被标为「有帮助」的次数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/indeed-api/company_reviews?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_fields_company_reviews>

#### `salaries`（薪资）

| 字段 | 含义 |
|---|---|
| `job_title` | 职位名称。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `salary` | 薪酬，原文透传（可能是区间文本而非数值）。 |
| `salary_type` | 薪酬周期（年/月/时）。 |
| `reported_count` | 报告该项的人数。 |
| `company_name` | 公司名称。 |
| `company_salary_count` | 公司薪酬数据的样本数。 |
| `updated_at` | 信息更新时间。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/indeed-api/salaries?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_fields_salaries>

### 常见问题

**调用时要不要提供 Indeed 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_faq>

**能把 Indeed 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_faq>。

**用 Indeed 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Indeed 的哪些数据？**

Indeed 有 5 个能力：关键词搜索、主页或对象详情、公司评价、薪资、面试评价。每个能力的参数和返回字段见平台页 <https://everyinfra.com/indeed-api?utm_source=github&utm_medium=example_repo&utm_campaign=indeed-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py jobs "python developer" --out jobs.csv` | 2026-11-29 18:59 | 15 | $0.001389 |
| `python main.py company https://www.indeed.com/cmp/Microsoft` | 2026-11-29 19:31 | 1 | $0.001389 |
| `python main.py reviews Microsoft --out reviews.csv` | 2026-11-29 18:59 | 20 | $0.001389 |
| `python main.py salaries Microsoft --out salaries.csv` | 2026-11-29 18:59 | 17 | $0.001389 |

`company_reviews` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "69ec061ce9aa3d3a",
  "rating": "5",
  "helpful_count": "0",
  "posted_at": "2026-11-25T00:00:00+00:00",
  "rating_scale": "5"
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
