import static org.junit.Assert.assertEquals;
import java.math.BigDecimal;
import java.util.List;
import org.junit.Test;

public class PricingEngineTest {
    private static Order order(String segment, int qty) {
        return new Order(segment, List.of(new Line("A1", qty, new BigDecimal("10.00"))));
    }
    private final PricingEngine engine =
        new PricingEngine(List.of(new VolumeDiscount(), new WholesaleDiscount()));

    @Test public void retailSmallOrderPaysListPrice() {
        assertEquals(new BigDecimal("50.00"), engine.price(order("retail", 5)));
    }
    @Test public void volumeDiscountStartsAt100Units() {
        assertEquals(new BigDecimal("990.00"), engine.price(order("retail", 99)));
        assertEquals(new BigDecimal("950.00"), engine.price(order("retail", 100)));
    }
    @Test public void wholesaleAndVolumeDiscountsCombine() {
        assertEquals(new BigDecimal("855.00"), engine.price(order("wholesale", 100)));
    }
    @Test public void engineWithNoRulesReturnsSubtotal() {
        assertEquals(new BigDecimal("50.00"), new PricingEngine(List.of()).price(order("wholesale", 5)));
    }
}
