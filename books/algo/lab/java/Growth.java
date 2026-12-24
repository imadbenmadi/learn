import java.util.*;

/** Measured growth: O(n), O(n log n), O(n^2) as n doubles (best of 5 runs, after warm-up). */
public class Growth {
    static long linear(int[] a) { long s = 0; for (int x : a) s += x; return s; }
    static long nlogn(int[] a) { int[] b = a.clone(); Arrays.sort(b); return b[b.length / 2]; }
    static long quadratic(int[] a) {                       // count pairs with a[i] > a[j], i < j
        long c = 0;
        for (int i = 0; i < a.length; i++) for (int j = i + 1; j < a.length; j++) if (a[i] > a[j]) c++;
        return c;
    }
    interface F { long run(int[] a); }
    static double best(F f, int[] a) {
        double best = Double.MAX_VALUE;
        for (int r = 0; r < 7; r++) { long t = System.nanoTime(); f.run(a); best = Math.min(best, (System.nanoTime() - t) / 1e6); }
        return best;
    }
    public static void main(String[] args) {
        Random rnd = new Random(1);
        for (int w = 0; w < 12; w++) { int[] a = rnd.ints(1 << 20).toArray(); linear(a); nlogn(a); quadratic(Arrays.copyOf(a, 20000)); }
        System.out.println("       n     O(n) ms  ratio   O(n log n) ms  ratio");
        double pl = 0, pn = 0;
        for (int n = 1 << 20; n <= 1 << 24; n <<= 1) {
            int[] a = rnd.ints(n).toArray();
            double l = best(Growth::linear, a), s = best(Growth::nlogn, a);
            System.out.printf("%,11d %8.2f %6s %14.1f %6s%n", n, l, pl == 0 ? "" : String.format("%.2f", l / pl),
                s, pn == 0 ? "" : String.format("%.2f", s / pn));
            pl = l; pn = s;
        }
        System.out.println("       n   O(n^2) ms  ratio");
        double pq = 0;
        for (int n = 4000; n <= 64000; n *= 2) {
            int[] a = rnd.ints(n).toArray();
            double q = best(Growth::quadratic, a);
            System.out.printf("%,11d %10.1f %6s%n", n, q, pq == 0 ? "" : String.format("%.2f", q / pq));
            pq = q;
        }
    }
}
