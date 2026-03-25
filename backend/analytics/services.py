"""Service layer for store dashboard analytics."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, Iterable, List


DEMO_USER = {
    'username': 'admin',
    'password': 'Admin@123456',
    'displayName': '系统管理员',
    'roleName': '数据分析管理员',
    'avatarText': 'AD',
}


@dataclass(frozen=True)
class CityProfile:
    """Base profile used to synthesize sample city data."""

    code: str
    name: str
    region_code: str
    region_name: str
    base_store_count: int
    base_revenue: float
    base_customer_flow: int
    base_satisfaction: float


@dataclass(frozen=True)
class StoreTypeProfile:
    """Store type multiplier profile."""

    code: str
    name: str
    count_factor: float
    revenue_factor: float
    flow_factor: float
    satisfaction_factor: float


@dataclass(frozen=True)
class MonthProfile:
    """Monthly seasonal multiplier profile."""

    value: str
    factor: float


CITY_PROFILES = [
    CityProfile('beijing', '北京', 'north', '华北', 28, 1320.0, 182000, 91.2),
    CityProfile('tianjin', '天津', 'north', '华北', 19, 860.0, 123000, 89.4),
    CityProfile('hangzhou', '杭州', 'east', '华东', 24, 1180.0, 164000, 92.1),
    CityProfile('shanghai', '上海', 'east', '华东', 31, 1510.0, 205000, 93.0),
    CityProfile('shenzhen', '深圳', 'south', '华南', 26, 1410.0, 194000, 92.5),
    CityProfile('guangzhou', '广州', 'south', '华南', 27, 1360.0, 188000, 91.6),
]

STORE_TYPE_PROFILES = [
    StoreTypeProfile('convenience', '便利店', 1.28, 0.78, 1.16, 0.98),
    StoreTypeProfile('supermarket', '商超', 0.86, 1.24, 0.94, 1.01),
    StoreTypeProfile('boutique', '精品店', 0.58, 0.96, 0.71, 1.08),
]

MONTH_PROFILES = [
    MonthProfile('2025-01', 0.92),
    MonthProfile('2025-02', 0.95),
    MonthProfile('2025-03', 1.02),
    MonthProfile('2025-04', 1.05),
    MonthProfile('2025-05', 1.09),
    MonthProfile('2025-06', 1.12),
]


def authenticate_user(username: str, password: str) -> Dict[str, str]:
    """Validate the demo account used during UI development."""
    if username != DEMO_USER['username'] or password != DEMO_USER['password']:
        raise ValueError('用户名或密码错误，请使用演示账号登录。')

    return {
        'username': DEMO_USER['username'],
        'displayName': DEMO_USER['displayName'],
        'roleName': DEMO_USER['roleName'],
        'avatarText': DEMO_USER['avatarText'],
    }


def _build_records() -> List[Dict[str, object]]:
    """Create stable sample records for front-end integration and demos."""
    records = []
    for month_index, month in enumerate(MONTH_PROFILES):
        for city_index, city in enumerate(CITY_PROFILES):
            for store_type_index, store_type in enumerate(STORE_TYPE_PROFILES):
                offset = 1.0 + ((city_index + 1) * (store_type_index + 2) * 0.006)
                store_count = round(
                    city.base_store_count
                    * store_type.count_factor
                    * month.factor
                    * offset,
                )
                revenue = round(
                    city.base_revenue
                    * store_type.revenue_factor
                    * month.factor
                    * offset,
                    2,
                )
                customer_flow = round(
                    city.base_customer_flow
                    * store_type.flow_factor
                    * month.factor
                    * (1.0 + month_index * 0.012),
                )
                satisfaction = round(
                    min(
                        99.0,
                        city.base_satisfaction
                        * store_type.satisfaction_factor
                        * (0.996 + month_index * 0.004),
                    ),
                    1,
                )
                records.append(
                    {
                        'regionCode': city.region_code,
                        'regionName': city.region_name,
                        'cityCode': city.code,
                        'cityName': city.name,
                        'storeTypeCode': store_type.code,
                        'storeTypeName': store_type.name,
                        'month': month.value,
                        'storeCount': store_count,
                        'revenue': revenue,
                        'customerFlow': customer_flow,
                        'satisfaction': satisfaction,
                    },
                )
    return records


RECORDS = _build_records()


def get_filter_options() -> Dict[str, object]:
    """Return filter metadata consumed by the front-end form."""
    regions = []
    seen_regions = set()
    for city in CITY_PROFILES:
        if city.region_code in seen_regions:
            continue
        seen_regions.add(city.region_code)
        regions.append({'value': city.region_code, 'label': city.region_name})

    return {
        'regions': regions,
        'cities': [
            {
                'value': item.code,
                'label': item.name,
                'regionCode': item.region_code,
            }
            for item in CITY_PROFILES
        ],
        'storeTypes': [
            {'value': item.code, 'label': item.name}
            for item in STORE_TYPE_PROFILES
        ],
        'months': [
            {'value': item.value, 'label': item.value}
            for item in MONTH_PROFILES
        ],
    }


def _filter_records(
    records: Iterable[Dict[str, object]],
    region: str,
    city: str,
    store_type: str,
    month: str,
) -> List[Dict[str, object]]:
    """Apply dashboard filters."""
    filtered = []
    for record in records:
        if region and record['regionCode'] != region:
            continue
        if city and record['cityCode'] != city:
            continue
        if store_type and record['storeTypeCode'] != store_type:
            continue
        if month and record['month'] != month:
            continue
        filtered.append(record)
    return filtered


def _safe_average(values: Iterable[float]) -> float:
    """Return an average value or zero when the sequence is empty."""
    numbers = list(values)
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def _build_summary(records: List[Dict[str, object]]) -> Dict[str, object]:
    """Create summary card metrics."""
    return {
        'totalStores': sum(int(item['storeCount']) for item in records),
        'totalRevenue': round(sum(float(item['revenue']) for item in records), 2),
        'totalCustomerFlow': sum(int(item['customerFlow']) for item in records),
        'averageSatisfaction': round(
            _safe_average(float(item['satisfaction']) for item in records),
            1,
        ),
    }


def _build_heatmap(records: List[Dict[str, object]]) -> Dict[str, object]:
    """Build average revenue heatmap data by region and store type."""
    regions = []
    for city in CITY_PROFILES:
        if city.region_name not in regions:
            regions.append(city.region_name)
    store_types = [item.name for item in STORE_TYPE_PROFILES]

    grouped = defaultdict(list)
    for item in records:
        key = (item['regionName'], item['storeTypeName'])
        grouped[key].append(float(item['revenue']))

    values = []
    for y_index, region_name in enumerate(regions):
        for x_index, store_type_name in enumerate(store_types):
            avg_revenue = round(
                _safe_average(grouped[(region_name, store_type_name)]),
                2,
            )
            values.append([x_index, y_index, avg_revenue])

    return {
        'xAxis': store_types,
        'yAxis': regions,
        'values': values,
    }


def _build_scatter(records: List[Dict[str, object]]) -> List[Dict[str, object]]:
    """Build city-level scatter data."""
    grouped = defaultdict(
        lambda: {
            'cityName': '',
            'regionName': '',
            'revenue': 0.0,
            'customerFlow': 0,
            'storeCount': 0,
            'satisfaction': [],
        },
    )
    for item in records:
        bucket = grouped[item['cityCode']]
        bucket['cityName'] = item['cityName']
        bucket['regionName'] = item['regionName']
        bucket['revenue'] += float(item['revenue'])
        bucket['customerFlow'] += int(item['customerFlow'])
        bucket['storeCount'] += int(item['storeCount'])
        bucket['satisfaction'].append(float(item['satisfaction']))

    scatter = []
    for bucket in grouped.values():
        scatter.append(
            {
                'name': bucket['cityName'],
                'region': bucket['regionName'],
                'value': [
                    bucket['customerFlow'],
                    round(bucket['revenue'], 2),
                    bucket['storeCount'],
                    round(_safe_average(bucket['satisfaction']), 1),
                ],
            },
        )
    return scatter


def _build_stacked_bar(records: List[Dict[str, object]]) -> Dict[str, object]:
    """Build stacked bar data for store counts by region and store type."""
    regions = []
    for city in CITY_PROFILES:
        if city.region_name not in regions:
            regions.append(city.region_name)

    grouped = defaultdict(int)
    for item in records:
        grouped[(item['regionName'], item['storeTypeName'])] += int(item['storeCount'])

    series = []
    for store_type in STORE_TYPE_PROFILES:
        series.append(
            {
                'name': store_type.name,
                'data': [grouped[(region_name, store_type.name)] for region_name in regions],
            },
        )

    return {
        'categories': regions,
        'series': series,
    }


def _build_trend(records: List[Dict[str, object]]) -> Dict[str, object]:
    """Build monthly revenue trend data grouped by region."""
    months = [item.value for item in MONTH_PROFILES]
    regions = []
    for city in CITY_PROFILES:
        if city.region_name not in regions:
            regions.append(city.region_name)

    grouped = defaultdict(float)
    for item in records:
        grouped[(item['regionName'], item['month'])] += float(item['revenue'])

    series = []
    for region_name in regions:
        series.append(
            {
                'name': region_name,
                'data': [round(grouped[(region_name, month)], 2) for month in months],
            },
        )

    return {
        'categories': months,
        'series': series,
    }


def _build_rankings(records: List[Dict[str, object]]) -> List[Dict[str, object]]:
    """Build a ranking table for the highest-performing cities."""
    grouped = defaultdict(
        lambda: {
            'cityName': '',
            'regionName': '',
            'revenue': 0.0,
            'customerFlow': 0,
            'storeCount': 0,
        },
    )
    for item in records:
        bucket = grouped[item['cityCode']]
        bucket['cityName'] = item['cityName']
        bucket['regionName'] = item['regionName']
        bucket['revenue'] += float(item['revenue'])
        bucket['customerFlow'] += int(item['customerFlow'])
        bucket['storeCount'] += int(item['storeCount'])

    ranking = sorted(
        grouped.values(),
        key=lambda item: item['revenue'],
        reverse=True,
    )

    return [
        {
            'rank': index + 1,
            'cityName': item['cityName'],
            'regionName': item['regionName'],
            'revenue': round(item['revenue'], 2),
            'customerFlow': item['customerFlow'],
            'storeCount': item['storeCount'],
        }
        for index, item in enumerate(ranking[:6])
    ]


def get_dashboard_data(
    region: str = '',
    city: str = '',
    store_type: str = '',
    month: str = '',
) -> Dict[str, object]:
    """Return the full dashboard payload for the selected filters."""
    filtered_records = _filter_records(
        records=RECORDS,
        region=region,
        city=city,
        store_type=store_type,
        month=month,
    )

    return {
        'filters': {
            'region': region,
            'city': city,
            'storeType': store_type,
            'month': month,
        },
        'summary': _build_summary(filtered_records),
        'heatmap': _build_heatmap(filtered_records),
        'scatter': _build_scatter(filtered_records),
        'stackedBar': _build_stacked_bar(filtered_records),
        'trend': _build_trend(filtered_records),
        'ranking': _build_rankings(filtered_records),
        'recordCount': len(filtered_records),
    }
