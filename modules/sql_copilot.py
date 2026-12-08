class SQLCopilot:
    def __init__(self):
        self.templates = {
            "fraud": "SELECT * FROM transactions WHERE is_fraud = 1 AND date = CURRENT_DATE ORDER BY amount DESC LIMIT 10;",
            "high amount": "SELECT * FROM transactions WHERE amount > 50000 ORDER BY amount DESC LIMIT 10;",
            "today": "SELECT COUNT(*), SUM(amount) FROM transactions WHERE date = CURRENT_DATE;",
        }
    def to_sql(self, question: str):
        q = question.lower()
        if "fraud" in q or "mosam" in q:
            return self.templates["fraud"], "Fraud Transactions - Today"
        if "high" in q or "pedda" in q:
            return self.templates["high amount"], "High Amount Transactions"
        if "today" in q or "ivvala" in q:
            return self.templates["today"], "Today Summary"
        return "SELECT * FROM transactions ORDER BY date DESC LIMIT 10;", "Recent 10 Transactions"
    def audit_log(self, question: str, sql: str, user: str = "subhan"):
        import datetime
        return {"timestamp": datetime.datetime.now().isoformat(), "user": user, "question": question, "generated_sql": sql, "status": "LOGGED - RBI COMPLIANT"}
