# 接口文档

## 1. 说明

- 接口基础地址：`http://127.0.0.1:8000`
- 返回格式：`application/json`
- 当前版本使用样例数据，便于前后端联调
- 请求方式：`GET`、`POST`

## 2. 登录接口

### 接口地址

```text
POST /api/auth/login/
```

### 用途

用于当前演示版本的登录页面认证。

### 请求体

```json
{
  "username": "admin",
  "password": "Admin@123456"
}
```

### 示例响应

```json
{
  "message": "登录成功。",
  "user": {
    "username": "admin",
    "displayName": "系统管理员",
    "roleName": "数据分析管理员",
    "avatarText": "AD"
  }
}
```

### 说明

- 当前为演示账号认证，便于先完成前后端页面结构
- 后续可以替换为数据库用户表或权限系统

## 3. 获取筛选项

### 接口地址

```text
GET /api/filters/
```

### 用途

用于初始化前端筛选条件，包括区域、城市、门店类型、月份。

### 示例请求

```bash
curl http://127.0.0.1:8000/api/filters/
```

### 示例响应

```json
{
  "regions": [
    {
      "value": "north",
      "label": "华北"
    },
    {
      "value": "east",
      "label": "华东"
    },
    {
      "value": "south",
      "label": "华南"
    }
  ],
  "cities": [
    {
      "value": "beijing",
      "label": "北京",
      "regionCode": "north"
    }
  ],
  "storeTypes": [
    {
      "value": "convenience",
      "label": "便利店"
    }
  ],
  "months": [
    {
      "value": "2025-01",
      "label": "2025-01"
    }
  ]
}
```

### 字段说明

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `regions` | array | 区域列表 |
| `cities` | array | 城市列表 |
| `storeTypes` | array | 门店类型列表 |
| `months` | array | 月份列表 |

## 4. 获取大屏分析数据

### 接口地址

```text
GET /api/dashboard/
```

### 查询参数

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `region` | string | 否 | 区域编码，如 `north` |
| `city` | string | 否 | 城市编码，如 `hangzhou` |
| `storeType` | string | 否 | 门店类型编码，如 `supermarket` |
| `month` | string | 否 | 月份，如 `2025-03` |

### 示例请求

```bash
curl "http://127.0.0.1:8000/api/dashboard/?region=east&month=2025-03"
```

### 示例响应

```json
{
  "filters": {
    "region": "east",
    "city": "",
    "storeType": "",
    "month": "2025-03"
  },
  "summary": {
    "totalStores": 160,
    "totalRevenue": 7167.31,
    "totalCustomerFlow": 1124090,
    "averageSatisfaction": 92.3
  },
  "heatmap": {
    "xAxis": ["便利店", "商超", "精品店"],
    "yAxis": ["华北", "华东", "华南"],
    "values": [[0, 0, 0], [1, 0, 0]]
  },
  "scatter": [
    {
      "name": "杭州",
      "region": "华东",
      "value": [487487, 3182.48, 71, 92.0]
    }
  ],
  "stackedBar": {
    "categories": ["华北", "华东", "华南"],
    "series": [
      {
        "name": "便利店",
        "data": [0, 77, 0]
      }
    ]
  },
  "trend": {
    "categories": ["2025-01", "2025-02", "2025-03", "2025-04", "2025-05", "2025-06"],
    "series": [
      {
        "name": "华东",
        "data": [0, 0, 7167.31, 0, 0, 0]
      }
    ]
  },
  "ranking": [
    {
      "rank": 1,
      "cityName": "上海",
      "regionName": "华东",
      "revenue": 3984.83,
      "customerFlow": 636603,
      "storeCount": 89
    }
  ],
  "recordCount": 6
}
```

### 响应字段说明

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `filters` | object | 当前生效的筛选条件 |
| `summary` | object | 页面顶部汇总指标 |
| `heatmap` | object | 热力图数据 |
| `scatter` | array | 散点图数据 |
| `stackedBar` | object | 堆叠柱状图数据 |
| `trend` | object | 趋势折线图数据 |
| `ranking` | array | 排行表数据 |
| `recordCount` | number | 当前命中的底层记录数 |

### `summary` 字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `totalStores` | number | 门店总量 |
| `totalRevenue` | number | 总营业额，单位万元 |
| `totalCustomerFlow` | number | 总客流量 |
| `averageSatisfaction` | number | 平均满意度 |

### `heatmap` 字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `xAxis` | array | 热力图横轴，门店类型名称 |
| `yAxis` | array | 热力图纵轴，区域名称 |
| `values` | array | 热力图点位数据，格式为 `[xIndex, yIndex, value]` |

### `scatter` 字段

每一项格式如下：

```json
{
  "name": "杭州",
  "region": "华东",
  "value": [487487, 3182.48, 71, 92.0]
}
```

`value` 含义如下：

| 下标 | 说明 |
| --- | --- |
| `0` | 客流量 |
| `1` | 营业额 |
| `2` | 门店数 |
| `3` | 平均满意度 |

### `stackedBar` 字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `categories` | array | 区域名称列表 |
| `series` | array | 每种门店类型的一组柱状数据 |

### `trend` 字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `categories` | array | 月份列表 |
| `series` | array | 每个区域对应的一组趋势线数据 |

### `ranking` 字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 排名 |
| `cityName` | string | 城市名称 |
| `regionName` | string | 区域名称 |
| `revenue` | number | 营业额 |
| `customerFlow` | number | 客流量 |
| `storeCount` | number | 门店数量 |

## 5. 与真实数据对接建议

- 前端无需修改接口调用方式，只要保持返回 JSON 结构一致即可
- 后端优先替换 `backend/analytics/services.py` 的样例数据来源
- 如果你同学后续给的是 CSV、数据库表或 Spark 聚合结果，建议先在服务层统一转换成当前返回结构
