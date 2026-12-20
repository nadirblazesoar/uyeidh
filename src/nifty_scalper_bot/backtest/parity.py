# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Compatibility shim for legacy ``nifty_scalper_bot.backtest.parity`` imports."""

from __future__ import annotations

from nifty_scalper_bot.backtesting.parity import *  # noqa: F401,F403
from nifty_scalper_bot.backtesting.parity import __all__ as _CANONICAL_ALL

__all__ = _CANONICAL_ALL
