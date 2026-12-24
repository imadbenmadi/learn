import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicLong;

/** Lost updates: 8 threads x 1,000,000 increments with three implementations. */
public class RaceDemo {
    static long plain = 0;
    static long locked = 0;
    static final Object LOCK = new Object();
    static final AtomicLong atomic = new AtomicLong();

    public static void main(String[] args) throws Exception {
        int threads = 8, perThread = 1_000_000;
        run("plain long, count++", threads, perThread, () -> plain++, () -> plain);
        run("synchronized block", threads, perThread, () -> { synchronized (LOCK) { locked++; } }, () -> locked);
        run("AtomicLong.incrementAndGet", threads, perThread, atomic::incrementAndGet, atomic::get);
    }

    static void run(String name, int threads, int n, Runnable inc, java.util.function.LongSupplier value)
            throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(threads);
        long t0 = System.nanoTime();
        for (int t = 0; t < threads; t++) pool.submit(() -> { for (int i = 0; i < n; i++) inc.run(); });
        pool.shutdown();
        pool.awaitTermination(1, TimeUnit.MINUTES);
        long ms = (System.nanoTime() - t0) / 1_000_000;
        long expected = (long) threads * n;
        System.out.printf("%-28s %,11d of %,d  lost %,10d  %5d ms%n",
            name, value.getAsLong(), expected, expected - value.getAsLong(), ms);
    }
}
