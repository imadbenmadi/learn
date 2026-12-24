import java.util.*;

/** Same O(n) sum, different constants: primitive array vs boxed list vs linked list. */
public class Boxing {
    public static void main(String[] args) {
        int n = 5_000_000;
        int[] prim = new int[n];
        ArrayList<Integer> boxed = new ArrayList<>(n);
        LinkedList<Integer> linked = new LinkedList<>();
        for (int i = 0; i < n; i++) { prim[i] = i % 1000; boxed.add(i % 1000); linked.add(i % 1000); }
        for (int w = 0; w < 3; w++) { run(prim, boxed, linked, false); }
        run(prim, boxed, linked, true);
    }
    static void run(int[] prim, List<Integer> boxed, List<Integer> linked, boolean print) {
        long t0 = System.nanoTime(); long s1 = 0; for (int x : prim) s1 += x;
        long t1 = System.nanoTime(); long s2 = 0; for (int x : boxed) s2 += x;
        long t2 = System.nanoTime(); long s3 = 0; for (int x : linked) s3 += x;
        long t3 = System.nanoTime();
        if (print) {
            System.out.printf("sum of 5,000,000 ints (all O(n), equal sums: %b)%n", s1 == s2 && s2 == s3);
            System.out.printf("   int[] (contiguous primitives)       %7.1f ms%n", (t1 - t0) / 1e6);
            System.out.printf("   ArrayList<Integer> (boxed objects)  %7.1f ms%n", (t2 - t1) / 1e6);
            System.out.printf("   LinkedList<Integer> (node chasing)  %7.1f ms%n", (t3 - t2) / 1e6);
        }
    }
}
