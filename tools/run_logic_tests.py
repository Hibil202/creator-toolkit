#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run the HookCraft logic tests in QuickJS (no browser needed).

  python3 tools/run_logic_tests.py
"""
import json
import os
import sys

import quickjs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def main():
    ctx = quickjs.Context()
    try:
        ctx.eval(read("tools", "dom_stub.js"))
        ctx.eval(read("config.js"))
        ctx.eval(read("app.js"))
        ctx.eval(read("tools", "test_logic.js"))
    except Exception as e:  # noqa: BLE001
        print("FAILED to load/test: %s" % e)
        return 1

    raw = ctx.eval("globalThis.__RESULT__")
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    res = json.loads(str(raw))

    for row in res["rows"]:
        mark = "ok  " if row["pass"] else "FAIL"
        print("%s  %s%s" % (mark, row["name"], "" if row["pass"] else "   -> " + row["detail"]))
    print("-" * 60)
    print("%d checks, %d failed" % (res["total"], res["failed"]))
    return 0 if res["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
