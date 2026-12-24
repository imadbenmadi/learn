import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.List;

/** Strategy pattern: each pricing rule is a small class behind one interface. */
interface PricingRule {
    BigDecimal apply(Order order, BigDecimal current);
}

record Line(String sku, int qty, BigDecimal unitPrice) {
    BigDecimal net() { return unitPrice.multiply(BigDecimal.valueOf(qty)); }
}

record Order(String customerSegment, List<Line> lines) {
    BigDecimal subtotal() { return lines.stream().map(Line::net).reduce(BigDecimal.ZERO, BigDecimal::add); }
}

final class VolumeDiscount implements PricingRule {
    public BigDecimal apply(Order o, BigDecimal cur) {
        int units = o.lines().stream().mapToInt(Line::qty).sum();
        return units >= 100 ? cur.multiply(new BigDecimal("0.95")) : cur;
    }
}

final class WholesaleDiscount implements PricingRule {
    public BigDecimal apply(Order o, BigDecimal cur) {
        return "wholesale".equals(o.customerSegment()) ? cur.multiply(new BigDecimal("0.90")) : cur;
    }
}

/** The engine depends on the abstraction; new rules need no change here (open/closed). */
final class PricingEngine {
    private final List<PricingRule> rules;
    PricingEngine(List<PricingRule> rules) { this.rules = List.copyOf(rules); }
    BigDecimal price(Order order) {
        BigDecimal total = order.subtotal();
        for (PricingRule r : rules) total = r.apply(order, total);
        return total.setScale(2, RoundingMode.HALF_EVEN);
    }
}
