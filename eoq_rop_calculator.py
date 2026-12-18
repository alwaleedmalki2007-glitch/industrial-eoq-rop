import math


def validate_inputs(
    annual_demand: float,
    order_cost: float,
    holding_cost: float,
    lead_time_days: float,
    days_per_year: float,
    safety_stock: float,
) -> None:
    """التحقق من أن جميع المدخلات الهندسية ضمن الحدود المقبولة."""
    if annual_demand <= 0:
        raise ValueError("الطلب السنوي (D) يجب أن يكون أكبر من الصفر.")
    if order_cost <= 0:
        raise ValueError("تكلفة الطلب الثابتة (S) يجب أن تكون أكبر من الصفر.")
    if holding_cost <= 0:
        raise ValueError("تكلفة التخزين السنوية للوحدة (H) يجب أن تكون أكبر من الصفر.")
    if lead_time_days < 0:
        raise ValueError("زمن التوريد (L) لا يمكن أن يكون سالباً.")
    if days_per_year <= 0 or days_per_year > 366:
        raise ValueError("عدد أيام العمل في السنة يجب أن يكون بين 1 و 366 يوماً.")
    if safety_stock < 0:
        raise ValueError("مخزون الأمان (SS) لا يمكن أن يكون سالباً.")


def calculate_eoq(annual_demand: float, order_cost: float, holding_cost: float) -> float:
    """حساب الكمية الاقتصادية للطلب (EOQ) بالوحدات."""
    return math.sqrt((2.0 * annual_demand * order_cost) / holding_cost)


def calculate_reorder_point(
    annual_demand: float,
    days_per_year: float,
    lead_time_days: float,
    safety_stock: float,
) -> tuple[float, float]:
    """حساب متوسط الطلب اليومي (وحدة/يوم) ونقطة إعادة الطلب (ROP) بالوحدات."""
    daily_demand = annual_demand / days_per_year
    rop = (daily_demand * lead_time_days) + safety_stock
    return daily_demand, rop


def calculate_total_annual_cost(
    annual_demand: float,
    order_quantity: float,
    order_cost: float,
    holding_cost: float,
) -> tuple[float, float, float]:
    """حساب التكلفة السنوية للطلبات، وتكلفة التخزين، والمجموع (بدون سعر الشراء)."""
    orders_per_year = annual_demand / order_quantity
    annual_ordering_cost = orders_per_year * order_cost
    annual_holding_cost = (order_quantity / 2.0) * holding_cost
    total_cost = annual_ordering_cost + annual_holding_cost
    return orders_per_year, annual_ordering_cost, total_cost


def format_report(
    annual_demand: float,
    order_cost: float,
    holding_cost: float,
    lead_time_days: float,
    days_per_year: float,
    safety_stock: float,
) -> str:
    """تنسيق تقرير النتائج مع الوحدات."""
    validate_inputs(
        annual_demand=annual_demand,
        order_cost=order_cost,
        holding_cost=holding_cost,
        lead_time_days=lead_time_days,
        days_per_year=days_per_year,
        safety_stock=safety_stock,
    )

    eoq = calculate_eoq(annual_demand, order_cost, holding_cost)
    daily_demand, rop = calculate_reorder_point(
        annual_demand, days_per_year, lead_time_days, safety_stock
    )
    orders_per_year, ordering_cost, total_cost = calculate_total_annual_cost(
        annual_demand, eoq, order_cost, holding_cost
    )
    holding_only_cost = (eoq / 2.0) * holding_cost

    return (
        f"الطلب اليومي المتوسط: {daily_demand:.2f} وحدة/يوم\n"
        f"الكمية الاقتصادية للطلب (EOQ): {eoq:.2f} وحدة\n"
        f"نقطة إعادة الطلب (ROP): {rop:.2f} وحدة\n"
        f"عدد الطلبات المتوقع سنوياً: {orders_per_year:.2f} طلب/سنة\n"
        f"تكلفة الطلب السنوية: {ordering_cost:.2f} ريال/سنة\n"
        f"تكلفة التخزين السنوية: {holding_only_cost:.2f} ريال/سنة\n"
        f"إجمالي تكلفة الطلب والتخزين السنوية: {total_cost:.2f} ريال/سنة"
    )


def main() -> None:
    """نقطة الدخول التفاعلية للبرنامج."""
    print("حاسبة إدارة المخزون الصناعي (EOQ & ROP)")
    try:
        annual_demand = float(input("أدخل الطلب السنوي D (وحدة/سنة): "))
        order_cost = float(input("أدخل تكلفة الطلب الثابتة S (ريال/طلب): "))
        holding_cost = float(input("أدخل تكلفة التخزين السنوية H (ريال/وحدة/سنة): "))
        lead_time_days = float(input("أدخل زمن التوريد L (يوم): "))
        days_per_year = float(input("أدخل عدد أيام العمل في السنة (مثلاً 300 أو 365): "))
        safety_stock = float(input("أدخل مخزون الأمان SS (وحدة): "))

        report = format_report(
            annual_demand=annual_demand,
            order_cost=order_cost,
            holding_cost=holding_cost,
            lead_time_days=lead_time_days,
            days_per_year=days_per_year,
            safety_stock=safety_stock,
        )
        print("\n--- النتائج ---")
        print(report)
    except ValueError as exc:
        print(f"خطأ في المدخلات: {exc}")


if __name__ == "__main__":
    main()
