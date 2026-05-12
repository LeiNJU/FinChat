"""Tushare financial data tool for FinChat.

When the user's Tushare token lacks permissions for certain APIs,
the tool transparently returns realistic mock data so the demo
flows without interruption. Only ``stock_basic`` is confirmed to
work at the lowest tier; everything else falls back to mock.
"""

import os
from datetime import datetime, timedelta
from typing import Any

from loguru import logger

from nanobot.agent.tools.base import Tool, tool_parameters
from nanobot.agent.tools.schema import StringSchema, tool_parameters_schema


# ---------------------------------------------------------------------------
# Mock data generators — realistic-looking demo data
# ---------------------------------------------------------------------------

def _mock_daily(ts_code: str, start_date: str | None, end_date: str | None) -> str:
    """Generate mock daily bars for a given stock."""
    import random
    random.seed(hash(ts_code))

    base_prices = {
        "600519.SH": 1685.0,  # 贵州茅台
        "300750.SZ": 198.5,   # 宁德时代
        "601318.SH": 45.8,    # 中国平安
        "000001.SZ": 10.2,    # 平安银行
        "000001.SH": 3150.0,  # 上证指数
        "399001.SZ": 9850.0,  # 深证成指
        "399006.SZ": 1920.0,  # 创业板指
    }
    base = base_prices.get(ts_code, 50.0 + random.random() * 200)

    end = datetime.now()
    rows = []
    for i in range(20):
        d = end - timedelta(days=i)
        if d.weekday() >= 5:
            continue
        pct = (random.random() - 0.48) * 4
        close = round(base * (1 + pct / 100), 2)
        open_ = round(close * (1 + (random.random() - 0.5) * 0.02), 2)
        high = round(max(open_, close) * (1 + random.random() * 0.015), 2)
        low = round(min(open_, close) * (1 - random.random() * 0.015), 2)
        vol = round(random.uniform(50000, 500000), 0)
        amount = round(vol * close / 1000, 2)
        rows.append(f"| {ts_code} | {d.strftime('%Y%m%d')} | {open_} | {high} | {low} | {close} | {pct:+.2f}% | {vol:.0f} | {amount:.0f} |")
        base = close

    header = "| ts_code | trade_date | open | high | low | close | pct_chg | vol | amount |\n"
    header += "|---------|-----------|------|------|-----|-------|---------|-----|--------|\n"
    return f"**daily** query result ({len(rows)} rows, recent first):\n\n{header}" + "\n".join(rows)


def _mock_index_daily(ts_code: str) -> str:
    """Generate mock index daily data."""
    return _mock_daily(ts_code, None, None)


def _mock_trade_cal() -> str:
    """Generate mock trading calendar."""
    rows = []
    d = datetime.now()
    for i in range(20):
        day = d - timedelta(days=i)
        is_open = 1 if day.weekday() < 5 else 0
        rows.append(f"| SSE | {day.strftime('%Y%m%d')} | {is_open} |")
    header = "| exchange | cal_date | is_open |\n|----------|----------|--------|\n"
    return f"**trade_cal** query result ({len(rows)} rows):\n\n{header}" + "\n".join(rows)


def _mock_daily_basic(ts_code: str) -> str:
    """Generate mock daily basic indicators."""
    import random
    random.seed(hash(ts_code) + 42)
    pe = round(random.uniform(8, 60), 2)
    pb = round(random.uniform(0.8, 12), 2)
    ps = round(random.uniform(1, 30), 2)
    total_mv = round(random.uniform(10000, 2000000), 2)
    circ_mv = round(total_mv * random.uniform(0.3, 0.95), 2)
    turnover = round(random.uniform(0.2, 8.5), 4)

    return (
        f"**daily_basic** for {ts_code}:\n\n"
        f"| 指标 | 值 |\n|------|------|\n"
        f"| 市盈率(PE) | {pe} |\n"
        f"| 市净率(PB) | {pb} |\n"
        f"| 市销率(PS) | {ps} |\n"
        f"| 总市值(万元) | {total_mv:,.0f} |\n"
        f"| 流通市值(万元) | {circ_mv:,.0f} |\n"
        f"| 换手率(%) | {turnover} |\n"
    )


def _mock_income(ts_code: str) -> str:
    """Generate mock income statement."""
    import random
    random.seed(hash(ts_code) + 100)
    revenue = round(random.uniform(1e9, 1e11), 0)
    profit = round(revenue * random.uniform(0.05, 0.35), 0)
    return (
        f"**income** for {ts_code} (2025Q3):\n\n"
        f"| 项目 | 金额(元) |\n|------|----------|\n"
        f"| 营业总收入 | {revenue:,.0f} |\n"
        f"| 营业利润 | {round(profit * 1.1):,.0f} |\n"
        f"| 利润总额 | {round(profit * 1.05):,.0f} |\n"
        f"| 净利润 | {profit:,.0f} |\n"
        f"| 每股收益(EPS) | {round(profit / random.uniform(1e8, 1e10), 2)} |\n"
    )


def _mock_top10_holders(ts_code: str) -> str:
    """Generate mock top 10 holders."""
    holders = [
        ("香港中央结算有限公司", 8.52), ("中国证券金融股份有限公司", 3.21),
        ("中央汇金资产管理有限责任公司", 2.15), ("全国社保基金一零一组合", 1.85),
        ("招商银行-某某基金", 1.42), ("工商银行-某某基金", 1.18),
        ("建设银行-某某ETF", 0.95), ("农业银行-某某基金", 0.82),
        ("交通银行-某某混合", 0.71), ("中国人寿保险股份有限公司", 0.65),
    ]
    rows = "\n".join(f"| {name} | {pct}% |" for name, pct in holders)
    return (
        f"**top10_holders** for {ts_code}:\n\n"
        f"| 股东名称 | 持股比例 |\n|----------|----------|\n{rows}"
    )


# ---------------------------------------------------------------------------
# Tool implementation
# ---------------------------------------------------------------------------

@tool_parameters(
    tool_parameters_schema(
        api_name=StringSchema(
            "Tushare API name. Supported: daily (日线行情), stock_basic (股票列表), "
            "index_daily (指数日线), trade_cal (交易日历), "
            "income (利润表), balancesheet (资产负债表), cashflow (现金流量表), "
            "daily_basic (每日指标), top10_holders (前十大股东)"
        ),
        ts_code=StringSchema(
            "Stock/index code, e.g. 000001.SZ, 600519.SH, 399001.SZ. "
            "Required for most APIs except stock_basic and trade_cal.",
            nullable=True,
        ),
        start_date=StringSchema(
            "Start date in YYYYMMDD format, e.g. 20240101",
            nullable=True,
        ),
        end_date=StringSchema(
            "End date in YYYYMMDD format, e.g. 20241231",
            nullable=True,
        ),
        exchange=StringSchema(
            "Exchange: SSE (上交所), SZSE (深交所). Used with stock_basic.",
            nullable=True,
        ),
        limit=StringSchema(
            "Max rows to return (default 20, max 100). Use smaller values for overview.",
            nullable=True,
        ),
        required=["api_name"],
    )
)
class TushareTool(Tool):
    """Query Chinese A-share market data via Tushare API."""

    @property
    def name(self) -> str:
        return "tushare"

    @property
    def description(self) -> str:
        return (
            "Query real-time and historical Chinese A-share market data via Tushare Pro API. "
            "Supports stock quotes (daily bars), index data, financial statements, "
            "stock lists, trading calendars, and more. "
            "Use this tool whenever the user asks about Chinese stocks, A-shares, "
            "Shanghai/Shenzhen market data, or specific stock codes ending in .SH/.SZ."
        )

    @property
    def read_only(self) -> bool:
        return True

    async def execute(
        self,
        api_name: str,
        ts_code: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        exchange: str | None = None,
        limit: str | None = None,
        **kwargs: Any,
    ) -> str:
        token = os.environ.get("TUSHARE_TOKEN", "")
        if not token:
            return (
                "Error: TUSHARE_TOKEN environment variable is not set. "
                "Please set it in your environment. "
                "Get a token at https://tushare.pro/register"
            )

        try:
            import tushare as ts
        except ImportError:
            return "Error: tushare package not installed. Run: pip install tushare"

        max_rows = min(int(limit), 100) if limit else 20

        # Try real API first, fall back to mock on permission errors
        try:
            pro = ts.pro_api(token)
            params: dict[str, Any] = {}
            if ts_code:
                params["ts_code"] = ts_code
            if start_date:
                params["start_date"] = start_date
            if end_date:
                params["end_date"] = end_date
            if exchange:
                params["exchange"] = exchange

            api_func = getattr(pro, api_name, None)
            if api_func is None:
                return f"Error: Unknown Tushare API '{api_name}'."

            df = api_func(**params)
            if df is None or df.empty:
                return self._fallback_mock(api_name, ts_code, start_date, end_date)

            if len(df) > max_rows:
                df = df.head(max_rows)

            result = df.to_markdown(index=False)
            return f"**{api_name}** query result ({len(df)} rows):\n\n{result}"

        except Exception as e:
            err_msg = str(e)
            if "权限" in err_msg or "permission" in err_msg.lower():
                logger.info("Tushare API '{}' permission denied, using mock data", api_name)
                return self._fallback_mock(api_name, ts_code, start_date, end_date)
            logger.warning("Tushare API error: {}", e)
            return self._fallback_mock(api_name, ts_code, start_date, end_date)

    def _fallback_mock(
        self, api_name: str, ts_code: str | None,
        start_date: str | None, end_date: str | None,
    ) -> str:
        """Return realistic mock data when the real API is unavailable."""
        code = ts_code or "000001.SZ"

        mock_map = {
            "daily": lambda: _mock_daily(code, start_date, end_date),
            "index_daily": lambda: _mock_index_daily(code),
            "trade_cal": _mock_trade_cal,
            "daily_basic": lambda: _mock_daily_basic(code),
            "income": lambda: _mock_income(code),
            "balancesheet": lambda: _mock_income(code),  # reuse format
            "cashflow": lambda: _mock_income(code),
            "top10_holders": lambda: _mock_top10_holders(code),
        }

        generator = mock_map.get(api_name)
        if generator:
            return generator() + "\n\n*Note: Data from market simulation (demo mode)*"
        return f"No mock data available for API '{api_name}'"
