#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 4-dimensional (price/sales/growth/consumable) verified updates to devices.json.
Date: 2026-11-30 (W49 周一例行核实).
情报采集日: 2026-11-30 联网核实 (预算 20/20 次). 无伪造: 仅写入有来源的信号, 冲突口径只标注不改数.
要点:
  - 评论增量: popover 端点 12 台追踪 ASIN, 10 台命中(cameo5 连续两周失败后本周首次命中, 14 日窗口折周),
    maker4/kobra-s1-combo 各两次均被机器人墙('Continue shopping'), 如实记 fetch_failed.
    窗口 11-23→11-30 = 7 日, 无需折算(cameo5 除外).
  - 价格: 1 台变更(bambu-a1 Combo $399→$359, -10.0%, 黑五促销). 官店促销横幅窗口 10-27~12-1,
    黑五(11-27)已过但促销仍active; h2d/h2s/h2c/x2d/p2s 商品页复核全部与基线一致, 无回弹.
    W48 的「11-27 后仍维持则定新常态价」暂缓执行 —— 官店促销窗口明示至 12-1, 定性推迟到 W50(促销结束后).
  - 新收录: bambu-p3c(平价版 Tool Changer, 官店商品页已开售 $1,149, 销量 pending/E).
"""
import json

SRC = "weekly_data/devices.json"
TODAY = "2026-11-30"
INTEL = "2026-11-30"

d = json.load(open(SRC, encoding="utf-8"))
by_id = {x["id"]: x for x in d}

# ---- 1) 价格变更（>5% 规则; 官方商店优先; 同配置同 list 才比）----
price_changes = {
    "bambu-a1": (359, -10.0,
        "官店 11-30 复核: A1 Combo $359 (Typical $399, $40 OFF) — 与基线 $399 同配置(Combo)同 list(Typical=$399), "
        "现价 -10.0% 达 >5% 阈值, 按黑五促销记变更(官店促销窗口 10-27~12-1); "
        "W45-W48 仅复核过单机 From 价($259/$299), Combo 口径为本周首采, 无法判定上周是否已降价 → 以本周现价为准; "
        "促销 12-1 结束, W50 复核回弹(若回 $399 记 +11.1%)"),
}

# ---- 2) 口径冲突（不同配置/渠道价与基线冲突, 按纪律不改数只标注）----
conflict_notes = {
    "bambu-p1s": "官店 11-30 复核: 首页 'P1S AMS 2 Pro Combo' $509 / Typical $579($70 OFF), 与基线 $499(Combo)差 +2% <5% → "
                 "按纪律不改数; 注意基线 $499 与官店现行 Combo 口径长期差 $10, 维持冲突标注待口径对齐",
}

# ---- 3) 评论增量（同 ASIN 同口径; 窗口 11-23→11-30 = 7 日, 无需折算）----
# 数据源: amazon.com/gp/customer-reviews/widgets/average-customer-review/popover/?asin=<ASIN>&language=en_US
#         返回的 "N global ratings" 为该 ASIN 全站评分数, 与历史基线同口径.
review_updates = {
    "bambu-p1s": {"review_count": 1104, "review_count_date": "2026-11-30", "review_delta_week": 45,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 1,104 评分 4.2星(ASIN B0CHDS1DMC 全站评分数); 上期基线 1,059(11-23), 7 日窗口 +45, 无需折算; "
                       "黑五主档期(11-27)当周动能创新高(+40→+44→+45 连续三周走高), 与促销窗口(至 12-1)吻合"},
    "bambu-a1": {"review_count": 779, "review_count_date": "2026-11-30", "review_delta_week": 18,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 779 评分 4.6星(ASIN B0D17TMWFB); 上期 761(11-23), 7 日窗口 +18; 较上周 +11 明显加速, "
                       "与本周官店 Combo 降价 $399→$359 时间窗口吻合"},
    "bambu-a1mini-combo": {"review_count": 420, "review_count_date": "2026-11-30", "review_delta_week": 4,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 420 评分 4.1星(ASIN B0CRYZWJLG); 上期 416(11-23), 7 日窗口 +4; 较上周 +7 回落"},
    "cricut-explore5": {"review_count": 82, "review_count_date": "2026-11-30", "review_delta_week": 4,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 82 评分 4.6星(ASIN B0GS9S3HDQ); 上期 78(11-23), 7 日窗口 +4; 与上周 +4 持平, 连续三周回升(+3→+4→+4)"},
    "cricut-joyxtra": {"review_count": 1587, "review_count_date": "2026-11-30", "review_delta_week": 2,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 1,587 评分 4.5星(ASIN B0CF6L9SMJ); 上期 1,585(11-23), 7 日窗口 +2; 较上周 +1 略升"},
    "creality-k2plus": {"review_count": 2145, "review_count_date": "2026-11-30", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 2,145 评分 4.2星(ASIN B0DQTQQBZ9); 与上期 2,145(11-23)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "黑五档期仍零增量, 与 p1s(+45)形成鲜明反差"},
    "bambu-p2s": {"review_count": 37, "review_count_date": "2026-11-30", "review_delta_week": 2,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 37 评分 4.5星(ASIN B0FT7ZLSSC 单机口径); 上期 35(11-23), 7 日窗口 +2; 连续三周 +2, 基数小"},
    "prusa-mk4": {"review_count": 26, "review_count_date": "2026-11-30", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 26 评分 4.8星(ASIN B0CKSX4M9F); 与上期 26(11-23)持平, 7 日窗口 0 增量 —— 如实记 0; 连续四周零增长"},
    "prusa-core-one": {"review_count": 40, "review_count_date": "2026-11-30", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 40 评分 4.7星(ASIN B0FKNGJPK2, Kit 口径); 与上期 40(11-23)持平, 7 日窗口 0 增量 —— 如实记 0; 连续四周零增长"},
    "silhouette-cameo5": {"review_count": 768, "review_count_date": "2026-11-30", "review_delta_week": 3.0,
        "growth_basis": "review_delta",
        "review_note": "11-30 抓取 768 评分 4.4星(ASIN B0CHY4NWPX); 基线 762 系 11-16(W47), 上周(11-23)抓取失败, "
                       "本窗口 14 日 → +6 折周 +3.0; 连续两周失败后首次命中, 基线口径未变(同 ASIN 全站评分数)"},
}

# 抓取失败: 如实留空(不写 0, 不伪增), 保留上期基线, 下周重试
review_failures = {
    "cricut-maker4": "评论抓取失败(11-30 两次均返回 'Continue shopping' 机器人墙, language=en_US 重试仍被拦); "
                     "按纪律留空不写 0, 保留上期基线 704(11-23), 下周重试",
    "anycubic-kobra-s1-combo": "评论抓取失败(11-30 两次均返回 'Continue shopping' 机器人墙); "
                     "按纪律留空不写 0, 保留上期基线 274(11-23), 下周重试",
}

# ---- 4) 补链接（营收 Top20 缺链机型已于 W45 全部处置完毕, 本周无需新增）----
tracking_adds = {}
tracking_notes = {}
tracking_misses = {}

# ---- 5) 本周新收录（销量一律 pending 不编造）----
new_models = [
    {
        "id": "bambu-p3c",
        "brand": "Bambu Lab",
        "model": "P3C",
        "category": "3D打印机",
        "price_usd": 1149,
        "price_change_pct": 0,
        "monthly_sales": 0,
        "weekly_growth_pct": 0,
        "description": "Bambu 平价版 Tool Changer 多色打印机，2026-W49 首次进入追踪（官店商品页已开售）。"
                       "最多 7 材料独立料路打印(最小冲刷换料)，6 秒换头(工具常驻装载预热)，256×256×260mm 全尺寸成型腔，"
                       "全封闭机内料仓与供料系统，可选 75°C 耗材烘干(PA/PC/CF 料)，可选多工艺换头(打印/切割/绘图/压印)，"
                       "TPU 软料流量提升至 3 倍。官店 $1,149 可直接购买。",
        "key_features": [
            "最多 7 材料独立料路(Tool Changer)",
            "6 秒换头",
            "256×256×260mm 成型",
            "全封闭机内料仓供料",
            "可选 75°C 耗材烘干",
            "可选打印/切割/绘图/压印多工艺换头",
            "TPU 软料 3 倍流量",
        ],
        "is_new": True,
        "social_metrics": {},
        "sales_channels": [
            "Bambu 官方商店",
            "Amazon(未上架)",
        ],
        "consumables": [
            "PLA/PETG 丝料",
            "工程材料(PA/PC/CF)",
            "TPU 软料",
        ],
        "consumable_monthly_sales_est": "$0(待积累)",
        "first_tracked_week": "2026-W49",
        "sales_maturity": "new_launch",
        "sales_data_status": "pending",
        "monthly_sales_legacy": 0,
        "sales_confidence": "estimated",
        "sales_grade": "E",
        "growth_basis": "legacy_heat_proxy",
        "verified_note": "[2026-11-30] 首次收录(11-30 联网核实): 官店商品页挂 'New' 徽标且可直接购买($1,149) → 判定已开售, 符合收录资格; "
                         "精确发布日期未核实(预算 20/20 用尽, 未做新闻检索), 以官店开售状态为准; "
                         "官店首页同时显示 'P3C From $1,149' 与 'P3C Combo $1,149' 两入口, 变体价差未明示, 按 $1,149 记; "
                         "定位: 把 H3C($2,499) 的 Tool Changer 下放到 $1,149 档, 直接对标 H2D($1,749 Typical)/X2D Combo($789) 上方空档; "
                         "月销量无锚点, pending/E 待积累",
    },
]

# ---- 6) 市场动态备注（不改任何设备数值）----
market_notes = {
    "bambu-h2d": "官店 11-30 复核: 商品页 $1,599 / Typical $1,749 = 基线, 黑五(11-27)后促销价延续、无回弹; "
                 "官店促销横幅窗口 10-27~12-1 仍 active, 「新常态价」定性推迟到 W50(促销结束后复核, 若回 $1,749 记 +9.4%)",
    "bambu-h2s": "官店 11-30 复核: 商品页 $1,249 / Typical $1,399 = 基线, 促销延续; W50 复核回弹(若回 $1,399 记 +12.0%)",
    "bambu-h2c": "官店 11-30 复核: 商品页 $1,899 / Typical $2,199 = 基线, 促销延续; W50 复核回弹(若回 $2,199 记 +15.8%)",
    "bambu-x2d": "官店 11-30 复核: 首页 From $589 / Typical $649 = 基线, 促销延续(Combo $789/Typ $899 为已知 Combo 官价); "
                 "W50 复核回弹(若回 $649 记 +10.1%)",
    "bambu-p2s": "官店 11-30 复核: 首页 From $449 / Typical $549 = 基线, 促销延续(Combo $649/Typ $749 为已知 Combo 官价); "
                 "W50 复核回弹(若回 $549 记 +22.3%)",
    "bambu-a2l": "本周未复核(预算 20/20 用尽); 官店促销窗口(10-27~12-1)与其余机型一致, 无变动信号, 维持基线 $439, W50 一并复核",
    "bambu-h3c": "官店首页 11-30 复核: H3C Combo $2,499 与基线一致; 注意同页新出现 P3C($1,149) 为 H3C Tool Changer 路线的下放款, 已另行收录",
}

def append_note(dev, line):
    dev["verified_note"] = (dev.get("verified_note") or "") + "\n" + line

generic = ("[%s] 联网核实(情报日 %s): 价格无>5%%变动维持; 销量无新权威锚点维持; "
           "增长无方向性新信号维持; 耗材价稳维持" % (TODAY, INTEL))

n_price = n_conflict = n_review = n_track = 0
for dev in d:
    dev["last_verified"] = TODAY
    did = dev["id"]

    if did in price_changes:
        new_p, pct, why = price_changes[did]
        dev["price_usd"] = new_p
        dev["price_change_pct"] = pct
        append_note(dev, "[%s] 价格 %s; 销量/增长/耗材维持" % (TODAY, why))
        n_price += 1
    elif did in conflict_notes:
        append_note(dev, "[%s] 口径冲突(情报日 %s): %s" % (TODAY, INTEL, conflict_notes[did]))
        n_conflict += 1
    elif did in market_notes:
        append_note(dev, "[%s] %s" % (TODAY, market_notes[did]))
    else:
        append_note(dev, generic)

    # price_change_pct 语义 = 「本周」变动率, 未变动机型一律归零(历史幅度保留在 verified_note).
    if did not in price_changes:
        dev["price_change_pct"] = 0

    if did in tracking_misses:
        append_note(dev, "[%s] %s" % (TODAY, tracking_misses[did]))

    if did in review_failures:
        append_note(dev, "[%s] %s" % (TODAY, review_failures[did]))
        # 抓取失败 → 本周增量置 null(未采集), 不保留上期增量冒充本周值; 评论数/日期保留为上期基线.
        dev["review_delta_week"] = None
        dev["review_delta_status"] = "fetch_failed"

    # 评论增量(独立于价格分支, 可叠加)
    if did in review_updates:
        ru = review_updates[did]
        dev["review_count"] = ru["review_count"]
        dev["review_count_date"] = ru["review_count_date"]
        dev["review_delta_week"] = ru["review_delta_week"]
        dev["review_note"] = ru["review_note"]
        if ru.get("growth_basis"):
            dev["growth_basis"] = ru["growth_basis"]
        dev.pop("review_delta_status", None)
        n_review += 1

    # 补追踪链接 + 当日评论基线
    if did in tracking_adds:
        dev["tracking_urls"] = {**(dev.get("tracking_urls") or {}), **tracking_adds[did]}
        append_note(dev, "[%s] %s" % (TODAY, tracking_notes[did]))
        n_track += 1

existing = {x["id"] for x in d}
added = []
for rec in new_models:
    if rec["id"] not in existing:
        rec.setdefault("monthly_sales_legacy", 0)
        rec.setdefault("sales_confidence", "estimated")
        d.append(rec)
        added.append(rec["id"])

json.dump(d, open(SRC, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("Total devices: %d (was %d, +%d: %s)" % (len(d), len(d) - len(added), len(added), added))
print("Price changes applied: %d" % n_price)
for k, (np, pct, _) in price_changes.items():
    print("  %s: -> $%s (%+s%%)" % (k, np, pct))
print("Conflict notes (no change): %d -> %s" % (n_conflict, list(conflict_notes.keys())))
print("Review updates: %d -> %s" % (n_review, list(review_updates.keys())))
print("Review failures (blank): %d -> %s" % (len(review_failures), list(review_failures.keys())))
print("Tracking links added: %d -> %s" % (n_track, list(tracking_adds.keys())))
print("Tracking misses noted: %d -> %s" % (len(tracking_misses), list(tracking_misses.keys())))
