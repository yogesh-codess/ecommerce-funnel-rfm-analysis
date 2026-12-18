"""Reference KPI queries; timestamps are ISO strings, cutoff is exclusive."""
STAGES = ("product_view", "add_to_cart", "begin_checkout", "purchase")
def ordered_funnel(con):
    # Earliest valid event at each stage within the same user/session.
    ctes = ["s1 AS (SELECT user_id, session_id, MIN(event_time) AS t FROM events WHERE event_name='product_view' GROUP BY user_id, session_id)"]
    for i, stage in enumerate(STAGES[1:], 2):
        ctes.append(f"s{i} AS (SELECT e.user_id,e.session_id,MIN(e.event_time) AS t FROM events e JOIN s{i-1} p ON e.user_id=p.user_id AND e.session_id=p.session_id WHERE e.event_name='{stage}' AND e.event_time>p.t GROUP BY e.user_id,e.session_id)")
    query = "WITH " + ",".join(ctes) + " " + " UNION ALL ".join(f"SELECT {i}, COUNT(DISTINCT user_id) FROM s{i}" for i in range(1,5))
    return [count for _, count in sorted(con.execute(query).fetchall())]

def tie_scores(values):
    """Midrank quintile scores, equal values always receive equal scores."""
    from bisect import bisect_left, bisect_right
    ordered = sorted(values)
    n = len(ordered)
    return [min(5, 1 + (5 * (bisect_left(ordered,v)+bisect_right(ordered,v))) // (2*n)) for v in values] if n else []

def cohort_cells(cohort_month, last_complete_month, counts):
    """Month offsets through the observation boundary; missing observed months are zero."""
    def ordinal(month):
        year, m = map(int, month.split("-"))
        return year*12+m
    horizon = ordinal(last_complete_month)-ordinal(cohort_month)
    return [counts.get(i,0) for i in range(horizon+1)]
