from typing import Set, Tuple, List
import sqlglot
from sqlglot import exp
from .allowed_schema import ALLOWED_SCHEMA, MAX_LIMIT

class SQLPolicyError(ValueError):
    pass

def apply_sql_policy(sql: str) -> Tuple[str, List[str]]:
    sql = (sql or "").strip()
    if not sql:
        raise SQLPolicyError("SQL is empty")

    # 禁止多 statement
    stmts = sqlglot.parse(sql, read="postgres")
    if len(stmts) != 1:
        raise SQLPolicyError("Only single statement is allowed")

    tree = sqlglot.parse_one(sql, read="postgres")

    # 允許 WITH...SELECT
    select_node = tree.this if isinstance(tree, exp.With) else tree
    if not isinstance(select_node, exp.Select):
        raise SQLPolicyError("Only SELECT is allowed")

    # 禁止 UNION（先保守）
    if list(tree.find_all(exp.Union)):
        raise SQLPolicyError("UNION is not allowed")

    # 抽表/欄位
    tables: Set[str] = set(t.name for t in tree.find_all(exp.Table) if t.name)
    cols: Set[str] = set(c.name for c in tree.find_all(exp.Column) if c.name)

    # 表白名單
    for t in tables:
        if t not in ALLOWED_SCHEMA:
            raise SQLPolicyError(f"Table not allowed: {t}")

    # 欄位白名單（先用「全域欄位」簡化版）
    allowed_cols = set().union(*ALLOWED_SCHEMA.values())
    for c in cols:
        if c not in allowed_cols and c != "*":
            raise SQLPolicyError(f"Column not allowed: {c}")

    # 強制 LIMIT（若沒有就加，若太大就壓到 MAX_LIMIT）
    if select_node.args.get("limit") is None:
        select_node = select_node.limit(MAX_LIMIT)
        if isinstance(tree, exp.With):
            tree.set("this", select_node)
        else:
            tree = select_node
    else:
        try:
            n = int(select_node.args["limit"].expression.name)
            if n > MAX_LIMIT:
                select_node.set("limit", exp.Limit(expression=exp.Literal.number(MAX_LIMIT)))
        except Exception:
            raise SQLPolicyError("LIMIT must be a number")

    return tree.sql(dialect="postgres"), sorted(list(tables))
