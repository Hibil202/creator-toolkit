#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Boot app.js against a DOM stub and drive the real handlers (integration test).

  python3 tools/run_dom_tests.py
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
        ctx.eval(read("tools", "dom_stub_full.js"))
        ctx.eval(read("config.js"))
        ctx.eval(read("app.js"))
        ctx.eval(read("tools", "test_dom.js"))
    except Exception as e:  # noqa: BLE001
        print("FAILED to boot/test: %s" % e)
        return 1

    raw = ctx.eval("globalThis.__RESULT__")
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    res = json.loads(str(raw))
    for row in res["rows"]:
        print("%s  %s%s" % ("ok  " if row["pass"] else "FAIL", row["name"],
                           "" if row["pass"] else "   -> " + row["detail"]))
    print("-" * 60)
    print("%d checks, %d failed" % (res["total"], res["failed"]))
    return 0 if res["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
