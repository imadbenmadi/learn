import java.util.*;

/** HashMap with a good hashCode vs a constant hashCode (all keys collide). */
public class HashDemo {
    record GoodKey(int id) { }
    record BadKey(int id) { @Override public int hashCode() { return 42; } }
    record ComparableBadKey(int id) implements Comparable<ComparableBadKey> {
        @Override public int hashCode() { return 42; }
        public int compareTo(ComparableBadKey o) { return Integer.compare(id, o.id); }
    }
    public static void main(String[] args) {
        int n = 20_000;
        for (int w = 0; w < 2; w++) { time(n, GoodKey::new, false); }
        System.out.println("insert + look up 20,000 keys in java.util.HashMap:");
        time(n, GoodKey::new, true);
        time(n, BadKey::new, true);
        time(n, ComparableBadKey::new, true);
    }
    static <K> void time(int n, java.util.function.IntFunction<K> mk, boolean print) {
        long t = System.nanoTime();
        Map<K, Integer> m = new HashMap<>();
        for (int i = 0; i < n; i++) m.put(mk.apply(i), i);
        long found = 0; for (int i = 0; i < n; i++) if (m.get(mk.apply(i)) != null) found++;
        double ms = (System.nanoTime() - t) / 1e6;
        if (print) System.out.printf("   %-38s %8.1f ms  (found %,d)%n", mk.apply(0).getClass().getSimpleName()
            + (mk.apply(0) instanceof GoodKey ? ": spread hashes" : mk.apply(0) instanceof BadKey ? ": all hash to 42"
            : ": hash 42, Comparable"), ms, found);
    }
}
