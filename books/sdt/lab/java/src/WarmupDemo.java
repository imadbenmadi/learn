/** Why naive microbenchmarks lie: JIT warm-up and dead-code elimination. */
public class WarmupDemo {
    static long work(int n) {                       // sum of i*i mod 7, some real arithmetic
        long s = 0;
        for (int i = 0; i < n; i++) s += (long) i * i % 7;
        return s;
    }
    public static void main(String[] args) {
        long sink = 0;
        System.out.println("same call, 20 rounds of 2,000,000 iterations (microseconds per round):");
        StringBuilder sb = new StringBuilder("  ");
        for (int round = 1; round <= 20; round++) {
            long t0 = System.nanoTime();
            sink += work(2_000_000);
            long us = (System.nanoTime() - t0) / 1_000;
            sb.append(String.format("%6d", us));
            if (round % 10 == 0) { System.out.println(sb); sb = new StringBuilder("  "); }
        }
        long t0 = System.nanoTime();
        for (int k = 0; k < 50; k++) work(2_000_000);                // result ignored
        long ignored = (System.nanoTime() - t0) / 50_000;
        t0 = System.nanoTime();
        for (int k = 0; k < 50; k++) sink += work(2_000_000);        // result used
        long used = (System.nanoTime() - t0) / 50_000;
        System.out.printf("after warm-up: result ignored %d us/call, result used %d us/call (sink %d)%n",
            ignored, used, sink % 10);
    }
}
